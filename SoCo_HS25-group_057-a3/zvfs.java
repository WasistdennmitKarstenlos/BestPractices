import java.io.FileOutputStream;
import java.io.IOException;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.io.RandomAccessFile; 
import java.io.File;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.List;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;



public class zvfs {

    public static void produceEmptyFilesystem(String filename) throws IOException {
        // Open the file for writing (just like "wb" mode in Python)
        FileOutputStream f = new FileOutputStream(filename);

        // Create a buffer with space for the entire header (64 bytes)
        ByteBuffer header = ByteBuffer.allocate(64);
        header.order(ByteOrder.LITTLE_ENDIAN);

        // Write the name
        header.put("ZVFSDSK1".getBytes());   // First 8 bytes
        header.put((byte)1);           // Version number
        header.put((byte)0);           // Flags
        header.put((byte)0);           // Reserved0
        header.put((byte)0);           // Reserved0

        // short -> 2 bytes
        header.putShort((short)0);     // file count
        header.putShort((short)32);    // file capacity
        header.putShort((short)64);    // entry size
        header.put((byte)0);           // reserved1
        header.put((byte)0);           // reserved1
        header.putInt(64);       // file_table_offset
        header.putInt(33 * 64);        // data start
        header.putInt(33 * 64);        // Next free space
        header.putInt(0);       // free_entry_offset
        header.putShort((short)0);     // deleted files

        // Fill rest of header with zeroes
        header.put(new byte[26]);

        // Write finished header to file
        f.write(header.array());

        // Write the rest of the file as empty slots for files 
        byte[] emptyEntries = new byte[32 * 64];
        f.write(emptyEntries);
        f.close();
        System.out.println("Empty Filesystem \"" + filename + "\" created.");
    }


    public static void getInfoFile(String filename) throws IOException {
        try {
            // open file reading
            RandomAccessFile f = new RandomAccessFile(filename, "r");

            // Read header
            byte[] header = new byte[64];
            f.readFully(header);

            // read file_capacity (header[14] + header[15])
            int file_capacity = ByteBuffer.wrap(header).order(ByteOrder.LITTLE_ENDIAN).getShort(14) & 0xFFFF;

            int files_present = 0;
            int files_deleted = 0;

            // Move to start of file table
            f.seek(64);

            // Count entries in file table
            for (int i = 0; i < file_capacity; i++) {
                byte[] file_entry = new byte[64];
                f.readFully(file_entry);

                // if there is a name -> name_is_empty = 0
                int name_is_empty = 1;
                for (int j = 0; j < 32; j++) {
                    if (file_entry[j] != 0) {
                        name_is_empty = 0;
                        break;
                    }
                }

                // Deleted flag (byte 41)
                int flag_deleted = file_entry[41];

                if (flag_deleted == 1) {
                    files_deleted++;
                } else if (name_is_empty == 0) {
                    files_present++;
                }
            }
            f.close();

            File file = new File(filename);
            long size = file.length();

            System.out.println("File name: " + filename);
            System.out.println("Present files: " + files_present);
            System.out.println("Free slots: " + (file_capacity - files_present - files_deleted));
            System.out.println("Deleted files: " + files_deleted);
            System.out.println("Total file size: " + size + " bytes");
        } 
        catch (Exception e) {
        System.out.println("Fehler: " + e.getMessage());
        e.printStackTrace();
    }
}


    public static void addFileToFS(String fsFilename, String realFilename) throws IOException {
    //Read content of the real file into a byte array
        byte[] data = Files.readAllBytes(Paths.get(realFilename));

        // Convert filename to bytes and adjust length to 32 bytes
        byte[] name = padFilename(realFilename);

        // Open fs in read write mode
        RandomAccessFile f = new RandomAccessFile(fsFilename, "rw");

        // Read the header
        byte[] headerBytes = new byte[64];
        f.readFully(headerBytes);
        ByteBuffer header = ByteBuffer.wrap(headerBytes).order(ByteOrder.LITTLE_ENDIAN);

        // Extract info from header
        int fileCount = header.getShort(12) & 0xFFFF;
        int fileCapacity = header.getShort(14) & 0xFFFF;
        int entrySize = header.getShort(16) & 0xFFFF;
        int nextFreeOffset = alignTo64(header.getInt(28));

        // Check if file with same name already exists
        if(fileExistsInFS(f, realFilename, fileCapacity, entrySize) != -1){
            System.out.println("File " + realFilename + " already exists in filesystem! Please choose another name.");
            f.close();
            return;
        }

        // Search for a free entry in file table, 32 zeros
        long freeEntryPos = -1;
        for (int i = 0; i < fileCapacity; i++) {
            long entryPos = 64L + i * entrySize;
            f.seek(entryPos);
            byte[] entryName = new byte[32];
            f.readFully(entryName);

            boolean isFree = true;
            for (byte b : entryName) {
                if (b != 0) {
                    isFree = false;
                    break;
                }
            }
            if (isFree) {
                freeEntryPos = entryPos;
                break;
            }
        }

        // If no free entry found print message
        if (freeEntryPos == -1) {
            System.out.println("No free file entry found in the filesystem!");
            f.close();
            return;
        }

        // Here the file entry action begins
        // write name at free position
        f.seek(freeEntryPos);
        f.write(name);

        //start
        ByteBuffer buf = ByteBuffer.allocate(4).order(ByteOrder.LITTLE_ENDIAN);
        buf.putInt(nextFreeOffset);
        f.write(buf.array());

        // length
        buf.clear();
        buf.putInt(data.length);
        f.write(buf.array());

        f.write(new byte[] {0});     // type = 0
        f.write(new byte[] {0});     // flag = 0 not deleted
        f.write(new byte[] {0, 0});  // reserved0 

        // created timestamp 8 Bytes, UNIX-time in seconds
        long createdTime = System.currentTimeMillis() / 1000L;
        ByteBuffer timeBuf = ByteBuffer.allocate(8).order(ByteOrder.LITTLE_ENDIAN);
        timeBuf.putLong(createdTime);
        f.write(timeBuf.array());

        // reserved1
        f.write(new byte[12]);

        f.write(new byte[entrySize - 32 - 4 - 4 - 1 - 1 - 2 - 8 - 12]);  // pad rest of entry with 0

        // Append file data at end of fs file
        f.seek(f.length());
        f.write(data);
        int newNextFreeOffset = (int) f.length();
        int actualOffset = alignTo64(newNextFreeOffset);
        int difference = actualOffset - newNextFreeOffset;
        
        if (difference > 0) {
            f.write(new byte[difference]);
        }

        newNextFreeOffset = actualOffset;

        f.seek(newNextFreeOffset);

        // Update filesystem header
        fileCount++;

        buf = ByteBuffer.allocate(2).order(ByteOrder.LITTLE_ENDIAN);
        buf.putShort((short) fileCount);
        f.seek(12);                       // update file count
        f.write(buf.array());

        buf = ByteBuffer.allocate(4).order(ByteOrder.LITTLE_ENDIAN);
        buf.putInt(newNextFreeOffset);
        f.seek(28);                       // update Next free offset
        f.write(buf.array());

        f.close();

        // Inform that file was added
        System.out.println("Added file \"" + realFilename + "\" to filesystem \"" + fsFilename + "\".");

}

    static class ActiveFile {
            byte[] data;
            String name;
            int oldStart;
            int length;
            long time;
            int newStart;
        }


    public static void defragmentFileSystem(String fsFilename) throws IOException {
        RandomAccessFile f = new RandomAccessFile(fsFilename, "rw");
        byte[] headerBytes = new byte[64];
        f.readFully(headerBytes);
        ByteBuffer header = ByteBuffer.wrap(headerBytes).order(ByteOrder.LITTLE_ENDIAN);

        int fileCount = header.getShort(12) & 0xFFFF;
        int fileCapacity = header.getShort(14) & 0xFFFF;
        int entrySize = header.getShort(16) & 0xFFFF;
        int fileTableOffset = header.getInt(20);
        int dataTableOffset = header.getInt(24);

        int i = 0;
        int delCount = 0;
        List<ActiveFile> activeFiles = new ArrayList<>();

        while (i < fileCapacity) {
            f.seek(fileTableOffset + i * entrySize);
            byte[] entryBytes = new byte[entrySize];
            f.readFully(entryBytes);
            ByteBuffer entry = ByteBuffer.wrap(entryBytes).order(ByteOrder.LITTLE_ENDIAN);
            i +=1;
            byte[] nameBytes = Arrays.copyOfRange(entryBytes, 0, 32);
            int end = 0;
            while (end < nameBytes.length && nameBytes[end] != 0) {
                 end++;
            }
            String fileName = new String(nameBytes, 0, end, StandardCharsets.UTF_8);
            
            if (fileName.isEmpty()) {
                continue;
            }
            int deletedFlag = entryBytes[41] & 0xFF;
            boolean isDeleted = (deletedFlag == 1);
            if (isDeleted) {
                delCount += 1;
                continue;
            }

            
            
            int oldStartOffset = entry.getInt(32);
            int length = entry.getInt(36);
            long timestamp = entry.getLong(44);
            f.seek(oldStartOffset);
            byte[] fileData = new byte[length];
            f.readFully(fileData);

            ActiveFile file = new ActiveFile();
            file.data = fileData;
            file.name = fileName;
            file.oldStart = oldStartOffset;
            file.length = length;
            file.time = timestamp;
            file.newStart = 0;

            activeFiles.add(file);
        }
        int oldDataEnd = header.getInt(28);
        int currDataOffset = dataTableOffset;

        for (ActiveFile file : activeFiles) {
            currDataOffset = alignTo64(currDataOffset);
            int newStartOffset = currDataOffset;
            file.newStart = newStartOffset;
            currDataOffset = currDataOffset + file.length;
        }

        int freeEntryOffset;
        int flags;
        int nextFreeOffset = alignTo64(currDataOffset);
        int newFileCount = activeFiles.size();
        if (newFileCount < fileCapacity){
        flags = 0;
        freeEntryOffset = fileTableOffset + newFileCount*entrySize;
        }
        else{
            flags = 1;
            freeEntryOffset = 0;
        }
        f.seek(fileTableOffset);
        
        for (ActiveFile file : activeFiles){
            ByteBuffer entryBuf = ByteBuffer.allocate(entrySize).order(ByteOrder.LITTLE_ENDIAN);
            byte[] nameBytes = file.name.getBytes(StandardCharsets.UTF_8);
            nameBytes = Arrays.copyOf(nameBytes, 32);
            nameBytes[31] = 0;
            entryBuf.put(nameBytes);
            entryBuf.putInt(file.newStart);
            entryBuf.putInt(file.length);
            entryBuf.put((byte) 0);
            entryBuf.put((byte) 0);
            entryBuf.putShort((short) 0);
            entryBuf.putLong(file.time);
            entryBuf.put(new byte[12]);
            f.write(entryBuf.array());
        }
        int remainingEntries = fileCapacity - activeFiles.size();
        if (remainingEntries > 0) {
        f.write(new byte[remainingEntries * entrySize]);
        }
        for (ActiveFile file : activeFiles){
            f.seek(file.newStart);
            f.write(file.data);
        }
        f.setLength(nextFreeOffset);
        f.seek(9);
        f.write((byte) flags);
        f.seek(12);
        ByteBuffer fileCountBuffer = ByteBuffer.allocate(2).order(ByteOrder.LITTLE_ENDIAN);
        fileCountBuffer.putShort((short)newFileCount);
        f.write(fileCountBuffer.array());
        f.seek(28);
        ByteBuffer nextOffsetBuffer = ByteBuffer.allocate(4).order(ByteOrder.LITTLE_ENDIAN);
        nextOffsetBuffer.putInt((int)nextFreeOffset);
        f.write(nextOffsetBuffer.array());
        ByteBuffer entryOffsetBuffer = ByteBuffer.allocate(4).order(ByteOrder.LITTLE_ENDIAN);
        entryOffsetBuffer.putInt((int)freeEntryOffset);
        f.write(entryOffsetBuffer.array());
        ByteBuffer shortBuffer = ByteBuffer.allocate(2).order(ByteOrder.LITTLE_ENDIAN);
        shortBuffer.putShort((short)0);
        f.write(shortBuffer.array());

        int freedBytes = oldDataEnd - nextFreeOffset;
        System.out.printf("%d files have been defragmented and a total of %d bytes have been freed.%n", delCount, freedBytes);   
        f.close();   
}

private static int alignTo64(int n){
    if (n % 64 == 0) {
        return n;
    }
    return n + 64 - n%64;
}


    public static void showFile(String fsFilename, String realFilename) throws IOException {
        RandomAccessFile f = new RandomAccessFile(fsFilename, "rw");
        byte[] headerBytes = new byte[64];
        f.readFully(headerBytes);
        ByteBuffer header = ByteBuffer.wrap(headerBytes).order(ByteOrder.LITTLE_ENDIAN);

        int fileCapacity = header.getShort(14) & 0xFFFF;
        int entrySize = header.getShort(16) & 0xFFFF;
        int fileIndex = fileExistsInFS(f, realFilename, fileCapacity, entrySize);
        int fileTableOffset = header.getInt(20);

        if (fileIndex == -1) {
            System.out.println("File " + realFilename + " not found in filesystem!");
            f.close();
            return;
        }

        int entryOffset = fileTableOffset + fileIndex * entrySize;
        f.seek(entryOffset);
        byte[] entryBytes = new byte[entrySize];
        f.readFully(entryBytes);
        ByteBuffer entry = ByteBuffer.wrap(entryBytes).order(ByteOrder.LITTLE_ENDIAN);

        int fileDataStart = entry.getInt(32);
        int fileDataLength = entry.getInt(36);

        f.seek(fileDataStart);
        byte[] fileData = new byte[fileDataLength];
        f.readFully(fileData);
        String text = new String(fileData, StandardCharsets.UTF_8);
        System.out.println(text);
        f.close();
    }

    public static void getFileFromFS(String fsFilename, String realFilename) throws IOException{
        // Open fs in read write mode
        RandomAccessFile f = new RandomAccessFile(fsFilename, "rw");

        // Read the header
        byte[] headerBytes = new byte[64];
        f.readFully(headerBytes);
        ByteBuffer header = ByteBuffer.wrap(headerBytes).order(ByteOrder.LITTLE_ENDIAN);

        // Extract info from header
        int fileCapacity = header.getShort(14) & 0xFFFF;
        int entrySize = header.getShort(16) & 0xFFFF;

        int fileIndex = fileExistsInFS(f, realFilename, fileCapacity, entrySize);

        if (fileIndex == -1) {
            System.out.println("File " + realFilename + " not found in filesystem!");
            f.close();
            return;
        }

        // Read file entry
        f.seek(64 + fileIndex * entrySize);
        byte[] entry = new byte[entrySize];
        f.readFully(entry);
        ByteBuffer entryBuf = ByteBuffer.wrap(entry).order(ByteOrder.LITTLE_ENDIAN);

        // Get data position
        int curFileDataStart = entryBuf.getInt(32);
        int curFileDataLength = entryBuf.getInt(36);

        // Extract Data
        byte[] fileData = new byte[curFileDataLength];
        f.seek(curFileDataStart);
        f.readFully(fileData);
        
        Files.write(Paths.get(realFilename), fileData);
        
        f.close();

        System.out.println("Extracted " + realFilename + " to your disk.");
    }

    public static void removeFileFromFS(String fsFilename, String realFilename) throws IOException{
        // Open fs in read write mode
        RandomAccessFile f = new RandomAccessFile(fsFilename, "rw");

        // Read the header
        byte[] headerBytes = new byte[64];
        f.readFully(headerBytes);
        ByteBuffer header = ByteBuffer.wrap(headerBytes).order(ByteOrder.LITTLE_ENDIAN);

        // Extract info from header
        int fileCount = header.getShort(12) & 0xFFFF;
        int fileCapacity = header.getShort(14) & 0xFFFF;
        int entrySize = header.getShort(16) & 0xFFFF;
        int deletedFiles = header.getShort(36);

        int fileIndex = fileExistsInFS(f, realFilename, fileCapacity, entrySize);

        if (fileIndex == -1) {
            System.out.println("File " + realFilename + " not found in filesystem!");
            f.close();
            return;
        }

        // Update file_entry: Set flag to 1 
        f.seek(64 + fileIndex * entrySize + 41);
        f.write(new byte[] {1});

        // Update header: decrement file_count 
        ByteBuffer buf = ByteBuffer.allocate(2).order(ByteOrder.LITTLE_ENDIAN);
        buf.putShort((short) (fileCount - 1));
        f.seek(12);                      // update file count
        f.write(buf.array());

        // Update header: increment deletedFiles
        buf.clear();
        buf.putShort((short) (deletedFiles + 1));
        f.seek(36);                      // update file count
        f.write(buf.array());

        f.close();

        System.out.println("Deleted " + realFilename + "from your filesystem.");
    }

    public static void listFileFromFS(String fsFilename) throws IOException{
        // Open fs in read write mode
        RandomAccessFile f = new RandomAccessFile(fsFilename, "rw");

        // Read the header
        byte[] headerBytes = new byte[64];
        f.readFully(headerBytes);
        ByteBuffer header = ByteBuffer.wrap(headerBytes).order(ByteOrder.LITTLE_ENDIAN);

        // Extract info from header
        int fileCapacity = header.getShort(14) & 0xFFFF;
        int entrySize = header.getShort(16) & 0xFFFF;

        System.out.printf("%-32s %-15s %-20s%n", "Filename", "Size (bytes)", "Created (UNIX time)");
        System.out.println("--------------------------------------------------------------");
        
        for (int i = 0; i < fileCapacity; i++) {
            long entryPos = 64L + i * entrySize;
            f.seek(entryPos);
            byte[] entry = new byte[entrySize];
            f.readFully(entry);
            ByteBuffer entryBuf = ByteBuffer.wrap(entry).order(ByteOrder.LITTLE_ENDIAN);

            byte isDeleted = entry[41];
            boolean isUsed = false;
            for (int j = 0; j < 32; j++) {
                if (entry[j] != 0) {
                    isUsed = true;
                    break;
                }
            }

            if (isUsed && isDeleted == 0) {
                byte[] nameBytes = Arrays.copyOfRange(entry, 0, 32);
                String name = new String(nameBytes, StandardCharsets.UTF_8).trim();
                int size = entryBuf.getInt(36);
                long createdTime = entryBuf.getLong(40);

                System.out.printf("%-32s %-15d %-20d%n", name, size, createdTime);
            }
        }
        f.close();

    }

    // Helper method to check if file exists in filesystem
    // Returns index of file if found, -1 otherwise
    public static int fileExistsInFS(RandomAccessFile f, String filename, int fileCapacity, int entrySize) throws IOException {
        byte[] nameToFind = padFilename(filename);

        for (int i = 0; i < fileCapacity; i++) {
            long entryPos = 64L + i * entrySize;
            f.seek(entryPos);
            byte[] entry = new byte[64];
            f.readFully(entry);

            byte[] entryName = Arrays.copyOfRange(entry, 0, 32);
            byte isDeleted = entry[41];  // Flag is at byte 41, not 12

            if(Arrays.equals(nameToFind, entryName) && isDeleted == 0){
                return i;
            };
        }
        return -1;
    }

    // Helper method to pad filename to 32 bytes
    private static byte[] padFilename(String filename) {
        String basename = new File(filename).getName();
        byte[] paddedName = new byte[32];
        byte[] nameBytes = basename.getBytes(StandardCharsets.UTF_8);
        
        for (int i = 0; i < 32; i++) {
            if (i < nameBytes.length) {
                paddedName[i] = nameBytes[i];
            } else {
                paddedName[i] = 0;  // pad with zeros
            }
        }
        return paddedName;
    }

    public static void main(String[] args) throws IOException {
        if (args.length >= 2 && args[0].equals("mkfs")) {
            String filename = args[1];
            produceEmptyFilesystem(filename);
        } else if (args.length >= 2 && args[0].equals("gifs")) {
            String filename = args[1];
            getInfoFile(filename);
        } else if (args.length >= 3 && args[0].equals("addfs")) {
            String fsFilename = args[1];
            String realFilename = args[2];
            addFileToFS(fsFilename, realFilename);
        } else if (args.length >= 3 && args[0].equals("getfs")) {
            String fsFilename = args[1];
            String realFilename = args[2];
            getFileFromFS(fsFilename, realFilename);
        } else if (args.length >= 3 && args[0].equals("rmfs")) {
            String fsFilename = args[1];
            String realFilename = args[2];
            removeFileFromFS(fsFilename, realFilename);
        } else if (args.length >= 2 && args[0].equals("lsfs")) {
            String fsFilename = args[1];
            listFileFromFS(fsFilename);
        } else if (args.length >= 2 && args[0].equals("dfrgfs")) {
            String fsFilename = args[1];
            defragmentFileSystem(fsFilename);
        } else if (args.length >= 3 && args[0].equals("catfs")) {
            String filename = args[1];
            String realFilename = args[2];
            showFile(filename, realFilename);
        }
        else {
            System.out.println("Usage:");
            System.out.println("  java zvfs mkfs <filename>");
            System.out.println("  java zvfs gifs <filename>");
            System.out.println("  java zvfs addfs <filesystem> <datei>");
            System.out.println("  java zvfs getfs <filesystem> <datei>");
            System.out.println("  java zvfs rmfs <filesystem> <datei>");
            System.out.println("  java zvfs dfrgfs <filename>");
            System.out.println("  java zvfs catfs <filesystem> <datei>");
        } 
    } 
}




