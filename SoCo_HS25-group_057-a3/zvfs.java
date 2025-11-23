import java.io.FileOutputStream;
import java.io.IOException;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.io.RandomAccessFile; 
import java.io.File;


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


    public static void main(String[] args) throws IOException {
        if (args.length >= 2 && args[0].equals("mkfs")) {
            String filename = args[1];
            produceEmptyFilesystem(filename);
        } else if (args.length >= 2 && args[0].equals("gifs")) {
            String filename = args[1];
            getInfoFile(filename);
        }
        else {
        System.out.println("Usage:");
        System.out.println("  java zvfs mkfs <filename>");
        System.out.println("  java zvfs gifs <filename>");
    }
    } 
}




