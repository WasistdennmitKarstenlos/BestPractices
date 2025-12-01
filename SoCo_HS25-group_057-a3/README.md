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
echo The weather is nice today > test_file2.txt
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
Total file size: 2152 bytes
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
Total file size: 2152 bytes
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
1 file(s) have been deleted and a total of 24 bytes have been freed.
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




# Use of AI