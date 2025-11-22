import java.io.FileOutputStream;
import java.io.IOException;
import java.nio.ByteBuffer;

public class zvfs {
    public static void produceEmptyFilesystem(String filename) throws IOException {
        // Open the file for writing (just like "wb" mode in Python)
        FileOutputStream f = new FileOutputStream(filename);

        // Create a buffer with space for the entire header (64 bytes)
        ByteBuffer header = ByteBuffer.allocate(64);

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

    public static void main(String[] args) throws IOException {
    if (args.length >= 2 && args[0].equals("mkfs")) {
        String filename = args[1];
        produceEmptyFilesystem(filename);
    } 
    }
}



