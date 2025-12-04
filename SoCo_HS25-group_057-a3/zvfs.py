import struct
import sys
import os
import time

# Creates an emtpy filesystem 
def produce_empty_filesystem(filename):
    magic = b'ZVFSDSK1'       # 8 bytes
    version = 1               # 1 byte etc.
    flags = 0
    reserved0 = b'\x00\x00'
    file_count = 0
    file_capacity = 32
    file_entry_size = 64
    reserved1 = b'\x00\x00'   # 2 bytes
    file_table_offset = 64
    data_start_offset = 33 * 64
    next_free_offset = data_start_offset
    free_entry_offset = 0
    deleted_files = 0
    reserved2 = b'\x00' * 26  # Summary: header -> 64 bytes

    header = (
        magic +
        struct.pack('B', version) +   # B -> unsigned (positive) char 1 byte (Ganzzahl von 0 bis 255)
        struct.pack('B', flags) +
        reserved0 +
        struct.pack('H', file_count) + # H -> unsigned short 2 bytes (Ganzzahl von 0 bis 65535)
        struct.pack('H', file_capacity) +
        struct.pack('H', file_entry_size) +
        reserved1 +
        struct.pack('I', file_table_offset) + # I -> unsigned int 4 bytes
        struct.pack('I', data_start_offset) +
        struct.pack('I', next_free_offset) +
        struct.pack('I', free_entry_offset) +
        struct.pack('H', deleted_files) +
        reserved2
    )

    with open(filename, 'wb') as f:
        f.write(header)
        f.write(b'\x00' * (file_capacity * file_entry_size))  # file bigness filesystem1.zvfs -> 64 + 32 * 64 = 2112 bytes

    print(f'Empty Filesystem "{filename}" created.')

# Gets information for a specified file sytem
def get_info_file(filename):
    f = open(filename, 'rb')
    header = f.read(64)
    file_capacity = struct.unpack('H', header[14:16])[0]  
    file_entry_size = struct.unpack('H', header[16:18])[0]  
    file_table_offset = struct.unpack('I', header[20:24])[0]  

    files_present = 0
    files_deleted = 0
    f.seek(file_table_offset)

    for i in range(file_capacity):
        file_entry = f.read(file_entry_size)
        name = file_entry[0:32].split(b'\x00')[0]  #takes first 32 bytes and if name shorter cuts out zeros
        flag_deleted = file_entry[41]
        if flag_deleted == 1:
            files_deleted += 1
        elif name != b'':
            files_present += 1
    f.close()

    size = os.path.getsize(filename)
    print("File name:", filename)
    print("Present files:", files_present)
    print("Free slots:", file_capacity - files_present - files_deleted)
    print("Deleted files:", files_deleted)
    print("Total file size:", size, "bytes")

# Adds a file from your disk to the filesystem
def add_file_to_fs(fs_filename, real_filename):
    with open(real_filename, 'rb') as t:
        data = t.read()

    # Adjust name length to 32 bytes
    name = os.path.basename(real_filename).encode()
    if len(name) < 32:
        name = name + b'\x00' * (32 - len(name))
    else:
        name = name[:31] + b'\x00'

    with open(fs_filename, 'r+b') as f:
        header = f.read(64)
        file_count = struct.unpack('H', header[12:14])[0]
        file_capacity = struct.unpack('H', header[14:16])[0]
        entry_size = struct.unpack('H', header[16:18])[0]
        file_table_offset = struct.unpack('I', header[20:24])[0]
        next_free_offset = struct.unpack('I', header[28:32])[0]
        
        found, _, _ = find_file_entry (f, entry_size, file_capacity, real_filename, file_table_offset)
        if found:
            print(f"File {real_filename} already exists in filesystem! Please choose another name.")
            return

        # Find free file entry
        i = 0
        f.seek(file_table_offset)
        while i < file_capacity:
            entry = f.read(entry_size)
            if entry == b'\x00' * entry_size:
                free_entry = file_table_offset + i * entry_size
                break
            i += 1
        else:
            print("No free entry found!")
            return

        # Write file entry
        f.seek(free_entry)
        f.write(name)
        f.write(struct.pack('I', next_free_offset))
        f.write(struct.pack('I', len(data)))

        f.write(bytes([0]))        # type = 0
        f.write(bytes([0]))        # flag = 0 not deleted
        f.write(b'\x00\x00')       # reserved0

        created_time = int(time.time())
        f.write(struct.pack('Q', created_time))   #created

        f.write(b'\x00' * 12)        # reserved1

        # Padding with zeroes if rest is empty
        rest = entry_size - 32 - 4 - 4 - 1 - 1 - 2 - 8 - 12
        if rest > 0:
            f.write(b'\x00' * rest)

        # Write file data at the end
        f.seek(0, 2)      # Jump to end of file
        f.write(data)
        next_free = f.tell()    # f.tell() captures postion right now, wich is at the end of file
        actual_offset = align_to64(next_free)
        difference = actual_offset - next_free
        if difference: 
            f.write(b'\x00' * difference)
        next_free = actual_offset



        # Header: file_count and next_free_offset update
        file_count += 1
        f.seek(12)
        f.write(struct.pack('H', file_count))
        f.seek(28)
        f.write(struct.pack('I', next_free))

    print(f"Added {real_filename} to {fs_filename}")

# Extracts a file from the filesystem to your disk.
def get_file_from_fs(fs_filename, find_filename):
    with open(fs_filename, 'rb') as f:
        header = f.read(64)
        file_capacity = struct.unpack('H', header[14:16])[0]
        entry_size = struct.unpack('H', header[16:18])[0]
        file_table_offset = struct.unpack('I', header[20:24])[0]
        
        # Find file if exists
        found, _, entry = find_file_entry(f, entry_size, file_capacity, find_filename, file_table_offset)

        if not found:
            print("File not Found")
            return
        
        cur_filename = entry[0:32].split(b'\x00')[0].decode()
        
        # Get data position
        cur_file_data_start = struct.unpack('I', entry[32:36])[0]
        cur_file_data_length = struct.unpack('I', entry[36:40])[0]
        
        # Extract Data
        f.seek(cur_file_data_start)
        file_data = f.read(cur_file_data_length)
    
        
        with open(cur_filename, 'wb') as out:
            out.write(file_data)
            
        print(f"Extracted {cur_filename} to your disk.")
        
# Removes a file from the filesystem.
def remove_file_from_fs(fs_filename, delete_filename):
    with open(fs_filename, 'r+b') as f:
        header = f.read(64)
        file_count = struct.unpack('H', header[12:14])[0]
        file_capacity = struct.unpack('H', header[14:16])[0]
        entry_size = struct.unpack('H', header[16:18])[0]
        file_table_offset = struct.unpack('I', header[20:24])[0]
        deleted_files = struct.unpack('H', header[36:38])[0]
        
        # Find file if exists
        found, entry_index, _ = find_file_entry(f, entry_size, file_capacity, delete_filename, file_table_offset)

        if not found:
            print("File not Found")
            return
        
        # Update file_entry: Set flag to 1 
        f.seek(file_table_offset + entry_index * entry_size + 41)
        f.write(struct.pack('B', 1))
        
        # Update header: decrement file_count
        f.seek(12)
        f.write(struct.pack('H', file_count - 1))
        
        # Update header: increment deleted_files
        f.seek(36)
        f.write(struct.pack('H', deleted_files + 1))
        
        print(f"Deleted {delete_filename} from your filesystem.")
        
def list_from_fs(fs_filename):
    with open(fs_filename, 'r+b') as f:
        header = f.read(64)
        file_capacity = struct.unpack('H', header[14:16])[0]
        entry_size = struct.unpack('H', header[16:18])[0]
        
        print(f"{'Filename':<32} {'Size (bytes)':<15} {'Created (Unix timestamp)'}")
        print("-" * 80)  # Separator line
        for i in range(file_capacity):
            entry = f.read(entry_size)
            is_deleted = entry[41] == 1
            
            if not is_deleted and not entry == b'\x00' * entry_size:
                cur_filename = entry[0:32].split(b'\x00')[0].decode()
                file_size = struct.unpack('I', entry[36:40])[0]
                creation_time = struct.unpack('Q', entry[44:52])[0]
                print(f'{cur_filename:<32} {file_size:<15} {creation_time}')
            

    
# Utility function that returns a file_entry for a given find_filename if it exists in the file system.
def find_file_entry(f, entry_size, file_capacity, find_filename, file_table_offset):
        i = 0
        f.seek(file_table_offset)
        
        for i in range(file_capacity):
            entry = f.read(entry_size)
            cur_filename = entry[0:32].split(b'\x00')[0].decode()
            is_deleted = entry[41] == 1
            
            if cur_filename == find_filename and not is_deleted:
                # File exists
                return (True, i, entry)
        else:
            return (False, -1, None)
        

# To read binary file (Not in PDF/Project!)
def read_first150_bytes(filename):
    with open(filename, 'rb') as f:
        data = f.read(150)
        for i, byte in enumerate(data):
            print(f'Byte {i}: {byte:02x}')  # Ausgabe in Hex

def defragment_file_system(fs_filename):
     with open(fs_filename, 'r+b') as f:
        header = f.read(64)
        file_count = struct.unpack('H', header[12:14])[0]
        entry_size = struct.unpack('H', header[16:18])[0]
        file_capacity = struct.unpack('H', header[14:16])[0]
        file_table_offset = struct.unpack('I', header[20:24])[0]
        data_start_offset = struct.unpack('I', header[24:28])[0]

        i = 0
        active_files = []
        del_count = 0

        while i < file_capacity:
            f.seek(file_table_offset + i * entry_size)
            entry = f.read(entry_size)

            i += 1

            file_name = entry[0:32].split(b'\x00')[0].decode()
            if file_name == '':
                continue

            deleted_flag = entry[41]
            if deleted_flag:
                del_count += 1
                continue

            old_start_offset = struct.unpack('I', entry[32:36])[0]
            length = struct.unpack('I', entry[36:40])[0]
            timestamp = struct.unpack('Q', entry[44:52])[0]
            f.seek(old_start_offset)
            data = f.read(length)
            active_files.append({'data': data,'name': file_name, 'old_start': old_start_offset, 'length': length, 'time': timestamp, 'new_start': 0})
        

        old_total_data_end = struct.unpack('I', header[28:32])[0]

        current_data_offset = data_start_offset

        for file in active_files:
            current_data_offset = align_to64(current_data_offset)
            new_start_offset = current_data_offset
            file["new_start"] = new_start_offset
            current_data_offset = current_data_offset + file["length"]
        
        new_next_free_offset = align_to64(current_data_offset)
        new_file_count = len(active_files)
        if new_file_count < file_capacity:
            flags = 0
            free_entry_offset = file_table_offset + new_file_count * entry_size

        else:
            flags = 1
            free_entry_offset = 0
        
        f.seek(file_table_offset)

        for file in active_files:
            name = file["name"].encode()
            if len(name) < 32:
                name = name + b'\x00' * (32 - len(name))
            else:
                name = name[:31] + b'\x00'
            f.write(name)
            f.write(struct.pack('I', file["new_start"]))
            f.write(struct.pack('I', file["length"]))
            f.write(bytes([0]))  
            f.write(bytes([0]))  
            f.write(b'\x00\x00')
            f.write(struct.pack('Q', file["time"]))
            f.write(b'\x00' * 12)
        f.write(b'\x00' * (entry_size * (file_capacity - len(active_files))))

        for file in active_files:
            f.seek(file['new_start'])
            f.write(file['data'])
            difference = new_next_free_offset - f.tell()
            if difference: 
                f.write(b'\x00' * difference)
        

        f.seek(9)
        f.write(struct.pack('B', flags))
        f.seek(12)
        f.write(struct.pack('H', new_file_count))
        f.seek(28)
        f.write(struct.pack('I', new_next_free_offset))
        f.write(struct.pack('I', free_entry_offset))
        f.write(struct.pack('H', 0))
        f.truncate(new_next_free_offset)
        

        freed_bytes = old_total_data_end - new_next_free_offset
        print(f'{del_count} file(s) have been deleted and a total of {freed_bytes} bytes have been freed.')



def align_to64(numb):
    if numb % 64 == 0:
        return numb
    return numb + 64 - numb % 64


def show_file(fs_filename, real_filename):
     with open(fs_filename, 'rb') as f:
        header = f.read(64)
        file_capacity = struct.unpack('H', header[14:16])[0]
        entry_size = struct.unpack('H', header[16:18])[0]
        file_table_offset = struct.unpack('I', header[20:24])[0]  
        # Find file if exists
        found, _, entry = find_file_entry(f, entry_size, file_capacity, real_filename, file_table_offset)

        if not found:
            print("File not Found")
            return

        # Get data position
        cur_file_data_start = struct.unpack('I', entry[32:36])[0]
        cur_file_data_length = struct.unpack('I', entry[36:40])[0]

        f.seek(cur_file_data_start)
        file_data = f.read(cur_file_data_length)
        
        try:
            text = file_data.decode('utf-8')
            print(text)
        
        except UnicodeDecodeError: print('This file is binary and cannot be safely displayed.')




if __name__ == "__main__":
    command = sys.argv[1]
    fs_filename = sys.argv[2]
    if len(sys.argv) > 3:
        real_filename = sys.argv[3]

    # python zvfs.py mkfs filesystem1.zvfs
    if command == 'mkfs':
        produce_empty_filesystem(fs_filename)

    # Not in Project! To read binary file with python zvfs.py show filesystem1.zvfs
    elif command == 'showme':
        read_first150_bytes(fs_filename)

    elif command == 'gifs':
        get_info_file(fs_filename)

    elif command == 'addfs':
        add_file_to_fs(fs_filename, real_filename)
        
    elif command == 'getfs':
        get_file_from_fs(fs_filename, real_filename)
        
    elif command == 'rmfs':
        remove_file_from_fs(fs_filename, real_filename)
        
    elif command == 'lsfs':
        list_from_fs(fs_filename)

    elif command == 'dfrgfs':
        defragment_file_system(fs_filename)

    elif command == 'catfs':
        show_file(fs_filename, real_filename)
