import struct
import sys
import os


def produce_empty_filesystem(filename):
    magic = b'ZVFSDSK1'       # 8 bytes
    version = 1               # 1 byte etc.
    flags = 0
    reserved0 = b'\x00\x00'
    file_count = 0
    file_capacity = 32
    entry_size = 64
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
        struct.pack('H', entry_size) +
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
        f.write(b'\x00' * (32 * entry_size))  # file bigness filesystem1.zvfs -> 64 + 32 * 64 = 2112 bytes

    print(f'Empty Filesystem "{filename}" created.')


def get_info_file(filename):
    f = open(filename, 'rb')
    header = f.read(64)
    file_capacity = struct.unpack('H', header[14:16])[0]  # [0] because returns tuple

    files_present = 0
    files_deleted = 0
    f.seek(64)  # goes to byte 64

    for i in range(file_capacity):
        file_entry = f.read(64)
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


# To read binary file (Not in PDF/Project!)
def read_first150_bytes(filename):
    with open(filename, 'rb') as f:
        data = f.read(150)
        for i, byte in enumerate(data):
            print(f'Byte {i}: {byte:02x}')  # Ausgabe in Hex


if __name__ == "__main__":
    command = sys.argv[1]
    filename = sys.argv[2]

    # python zvfs.py mkfs filesystem1.zvfs
    if command == 'mkfs':
        produce_empty_filesystem(filename)

    # Not in Project! To read binary file with python zvfs.py show filesystem1.zvfs
    elif command == 'showme':
        read_first150_bytes(filename)

    elif command == 'gifs':
        get_info_file(filename)



