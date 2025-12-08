# Step 01: .zvfs management in python
## 1.1 Create a new filesystem called filesystem1 zvfs
### Input
```bash
python zvfs.py mkfs filesystem1.zvfs
```
### Output
```bash
Empty Filesystem "filesystem1.zvfs" created.
```

## 1.2 Create two test text files
### Input
```bash
echo Hello, world! > test_file1.txt
or Windows: [byte[]][char[]]"Hello, world!" + [byte[]]0x0A | Set-Content -Path test_file1.txt -Encoding Byte
echo The weather is nice today > test_file2.txt
or Windows: [byte[]][char[]]"The weather is nice today" + [byte[]]0x0A | Set-Content -Path test_file2.txt -Encoding Byte
```
### Output
(None)

## 1.3 Add both files to the filesystem
### Input
```bash
python zvfs.py addfs filesystem1.zvfs test_file1.txt
```
### Output
```bash
Added test_file1.txt to filesystem1.zvfs
```

### Input
```bash
python zvfs.py addfs filesystem1.zvfs test_file2.txt
```
### Output
```bash
Added test_file2.txt to filesystem1.zvfs
```

## 1.4 List all filesystem files
### Input
```bash
python zvfs.py lsfs filesystem1.zvfs
```
### Output
```bash
Filename                         Size (bytes)    Created (Unix timestamp)
--------------------------------------------------------------------------------
test_file1.txt                   14              1764581690
test_file2.txt                   26              1764581739
```

## 1.5 Print contents of test file1.txt from the filesystem
### Input
```bash
python zvfs.py catfs filesystem1.zvfs test_file1.txt
```
### Output
```bash
Hello, world!
```

## 1.6 Delete file test file1.txt from your disk, and restore it from the filesystem
### Input
```bash
rm test_file1.txt
python zvfs.py getfs filesystem1.zvfs test_file1.txt
```
### Output
```bash
Extracted test_file1.txt to your disk.
```

## 1.7 Get the information of the filesystem
### Input
```bash
python zvfs.py gifs filesystem1.zvfs
```
### Output
```bash
File name: filesystem1.zvfs
Present files: 2
Free slots: 30
Deleted files: 0
Total file size: 2240 bytes
```

## 1.8 Delete test file1.txt from the filesystem, and then get the information of the filesystem and list all filesystem files
### Input
```bash
python zvfs.py rmfs filesystem1.zvfs test_file1.txt
```
### Output
```bash
Deleted test_file1.txt from your filesystem.
```

### Input
```bash
python zvfs.py gifs filesystem1.zvfs
```
### Output
```bash
File name: filesystem1.zvfs
Present files: 1
Free slots: 30
Deleted files: 1
Total file size: 2240 bytes
```

### Input
```bash
python zvfs.py lsfs filesystem1.zvfs
```
### Output
```bash
Filename                         Size (bytes)    Created (Unix timestamp)
--------------------------------------------------------------------------------
test_file2.txt                   26              1764581739
```

### 1.9 Defragment the filesystem, and then get the information of the filesystem and list all filesystem files:
### Input
```bash
python zvfs.py dfrgfs filesystem1.zvfs
```
### Output
```bash
1 file(s) have been deleted and a total of 64 bytes have been freed.
```

### Input
```bash
python zvfs.py gifs filesystem1.zvfs
```
### Output
```bash
File name: filesystem1.zvfs
Present files: 1
Free slots: 31
Deleted files: 0
Total file size: 2176 bytes
```

### Input
```bash
python zvfs.py lsfs filesystem1.zvfs
```
### Output
```bash
Filename                         Size (bytes)    Created (Unix timestamp)
--------------------------------------------------------------------------------
test_file2.txt                   26              1764581739
```


# Step 02: .zvfs management in java
# Step 01: .zvfs management in java
## 1.1 Create a new filesystem called filesystem1 zvfs
### Input
```bash
java zvfs.java mkfs filesystem2.zvfs
```
### Output
```bash
Empty Filesystem "filesystem2.zvfs" created.
```

## 1.2 Create two test text files
### Input
```bash
echo Hello, world! > test_file1.txt
or Windows: [byte[]][char[]]"Hello, world!" + [byte[]]0x0A | Set-Content -Path test_file1.txt -Encoding Byte
echo The weather is nice today > test_file2.txt
or Windows: [byte[]][char[]]"The weather is nice today" + [byte[]]0x0A | Set-Content -Path test_file2.txt -Encoding Byte
```
### Output
(None)

## 1.3 Add both files to the filesystem
### Input
```bash
java zvfs.java addfs filesystem2.zvfs test_file1.txt
```
### Output
```bash
Added file "test_file1.txt" to filesystem "filesystem2.zvfs".
```

### Input
```bash
java zvfs.java addfs filesystem2.zvfs test_file2.txt
```
### Output
```bash
Added file "test_file2.txt" to filesystem "filesystem2.zvfs".
```

## 1.4 List all filesystem files
### Input
```bash
java zvfs.java lsfs filesystem2.zvfs
```
### Output
```bash
Filename                         Size (bytes)    Created (UNIX time) 
--------------------------------------------------------------
test_file1.txt                   14              1764958372
test_file2.txt                   26              1764958621
```

## 1.5 Print contents of test file1.txt from the filesystem
### Input
```bash
java zvfs.java catfs filesystem2.zvfs test_file1.txt
```
### Output
```bash
Hello, world!
```

## 1.6 Delete file test file1.txt from your disk, and restore it from the filesystem
### Input
```bash
rm test_file1.txt
java zvfs.java getfs filesystem2.zvfs test_file1.txt
```
### Output
```bash
Extracted test_file1.txt to your disk.
```

## 1.7 Get the information of the filesystem
### Input
```bash
java zvfs.java gifs filesystem2.zvfs
```
### Output
```bash
File name: filesystem2.zvfs
Present files: 2
Free slots: 30
Deleted files: 0
Total file size: 2240 bytes
```

## 1.8 Delete test file1.txt from the filesystem, and then get the information of the filesystem and list all filesystem files
### Input
```bash
java zvfs.java rmfs filesystem2.zvfs test_file1.txt
```
### Output
```bash
Deleted test_file1.txt from your filesystem.
```

### Input
```bash
java zvfs.java gifs filesystem2.zvfs
```
### Output
```bash
File name: filesystem2.zvfs
Present files: 1
Free slots: 30
Deleted files: 1
Total file size: 2240 bytes
```

### Input
```bash
java zvfs.java lsfs filesystem2.zvfs
```
### Output
```bash
Filename                         Size (bytes)    Created (UNIX time) 
--------------------------------------------------------------
test_file2.txt                   26              1764959090
```

### 1.9 Defragment the filesystem, and then get the information of the filesystem and list all filesystem files:
### Input
```bash
java zvfs.java dfrgfs filesystem2.zvfs
```
### Output
```bash
1 files have been defragmented and a total of 64 bytes have been freed.
```

### Input
```bash
java zvfs.java gifs filesystem2.zvfs
```
### Output
```bash
File name: filesystem2.zvfs
Present files: 1
Free slots: 31
Deleted files: 0
Total file size: 2176 bytes
```

### Input
```bash
java zvfs.java lsfs filesystem2.zvfs
```
### Output
```bash
Filename                         Size (bytes)    Created (UNIX time) 
--------------------------------------------------------------
test_file2.txt                   26              1764959090

```
# Challenging things while translating from Python to Java
-Very time consuming to write Code in Java
-The Syntax is completely new
-the struct library is so much easier than bytebuffer rituals

# Python Java Version Interoperability
Both version "work with each other"
A file/filesystem created by the Python version can be used by the Java
and the other way around. This has been tested sufficiently.
 
# Use of AI
1.How does struct pack and unpack work. Explain me deep with bytes
2.I dont get the addfs method. Can you explain me how is the structure with this. Where should I begin?
3.What does f.seek do
4.How does bytebuffer work in Java? Explain me deep and as if I am a kid
5.Why does eco in windows produces 32 byte files and how do I solve it???
6.explain the python struct module
7.explain f.write
8.but what if i need to read from a certain byte position?
9.does f.read(32) move 32 bytes ahead every time it is called?
10.is it possible that f.tell() remains the same after f.read()?
11.with open(fs_filename, 'rb') as f: give me the r, b, rb etc.
12.does f.read work the same in java and python?
13.how to set minimum length of print in java.
14.Why does freed_bytes become negative?
15.How does seek work exactly in the context of the ZVFS file?
16.How does seek work exactly in the context of the ZVFS file?
17.Which Java functions correspond to Python’s struct.unpack and reading bytes? What works differently between the languages?
18.In Java, can I use Files.readAllBytes(Paths.get(realFilename)) to read the header?
19.How can I make a list of dicts in Java and add elements to it?
20.How do I read the timestamp: timestamp = struct.unpack('Q', entry[44:52])[0] in Java?
