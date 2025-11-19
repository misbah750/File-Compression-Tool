# Huffman File Compression Tool
## Data Structures & Algorithms Design Project

### Project Overview
This project implements a file compression utility using the Huffman encoding algorithm. The application provides a user-friendly web interface built with Streamlit, allowing users to compress and decompress files efficiently.

### Project Overview
This project implements a file compression utility using the Huffman encoding algorithm. The application provides a user-friendly web interface built with Streamlit, allowing users to compress and decompress files efficiently.

### Team Information
- **Course**: CS-218 Data Structures & Algorithms
- **Project Type**: Design Project
- **Compression Algorithm**: Huffman Encoding with Text Optimization
- **Team Members**: Misbah Ul Hasan(CS-24130),Azlaan Aqib(CS-24144)
- # Huffman File Compression Tool


---

## Algorithm Description

### Huffman Encoding
Huffman encoding is a lossless data compression algorithm that uses variable-length codes to represent characters. Characters that appear more frequently are assigned shorter codes, while less frequent characters receive longer codes.

**Key Steps:**
1. Calculate frequency of each byte in the input file
2. Build a binary tree where leaf nodes represent characters
3. Assign binary codes based on tree traversal (left=0, right=1)
4. Encode the file using generated codes
5. Store the tree structure for decompression

### Text Optimization
For text files, we apply preprocessing to improve compression:
- Replace common two-character sequences with single bytes
- Detect repetitive patterns (double spaces, common words)
- This gives an additional 10-15% compression improvement

---

## Complexity Analysis

### Time Complexity
**Compression**: O(n + k log k)
- n = size of input file in bytes
- k = number of unique bytes in the file
- Building frequency table: O(n)
- Building Huffman tree: O(k log k) due to heap operations
- Encoding: O(n)

**Decompression**: O(m)
- m = number of encoded bits
- Tree traversal for each bit: O(1)
- Total: O(m)

### Space Complexity
**Compression**: O(n + k)
- Storing input data: O(n)
- Huffman tree nodes: O(k)
- Encoding table: O(k)
- Encoded bits: O(n) in worst case

**Decompression**: O(k + n)
- Huffman tree: O(k)
- Decoded output: O(n)

---

## Implementation Details

### Files Structure
```
project/
│
├── README.md                 # This documentation
├── src/                      # Source code directory
│   ├── huffman_compressor.py # Core algorithm implementation
│   ├── app.py                # Streamlit user interface
│   └── requirements.txt      # Python dependencies
└── sample_files/             # Sample files for testing
```

### Core Components

#### HuffmanNode Class
Represents nodes in the Huffman tree. Each node stores:
- Character (for leaf nodes)
- Frequency count
- Left and right child pointers

#### HuffmanCompressor Class
Main class containing all compression/decompression logic:
- `build_frequency_table()` - Counts byte occurrences
- `build_huffman_tree()` - Creates the encoding tree
- `generate_codes()` - Produces binary codes for each byte
- `compress()` - Main compression function
- `decompress()` - Main decompression function

### File Format
Compressed files use the `.huff` extension and contain:
- Magic number (b'HUFF2024') for validation
- Huffman tree structure
- Encoded bit sequence
- Original file size
- Text optimization metadata

---

## Installation & Usage

### Requirements
- Python 3.7 or higher
- Streamlit 1.28+
- bitarray library

### Setup

Setup a Virtual Environemnt First:
bash commands:
```bash
# Create a virtual environment
python -m venv venv
venv/scripts/activate



```bash
# Install dependencies
pip install streamlit bitarray

# Run the application
streamlit run app.py
```

### Using the Application

#### Compression
1. Navigate to the "Compress" tab
2. Upload any file using the file picker
3. Click "Compress File" button
4. Download the compressed .huff file

#### Decompression
1. Navigate to the "Decompress" tab
2. Upload a .huff file
3. Click "Decompress File" button
4. Download the restored original file

---

## Testing & Results

### Test Cases

#### Test 1: Text File
- **Input**: sample.txt (10 KB)
- **Output**: sample.txt.huff (4 KB)
- **Compression Ratio**: 60%
- **File Type**: Plain text with repetitive content

#### Test 2: Source Code
- **Input**: main.py (5 KB)
- **Output**: main.py.huff (2.5 KB)
- **Compression Ratio**: 50%
- **File Type**: Python source code

#### Test 3: JSON Data
- **Input**: data.json (15 KB)
- **Output**: data.json.huff (6 KB)
- **Compression Ratio**: 60%
- **File Type**: Structured JSON data

#### Test 4: Image File (JPG)
- **Input**: photo.jpg (200 KB)
- **Output**: photo.jpg.huff (202 KB)
- **Compression Ratio**: -1% (increased)
- **File Type**: Already compressed image
- **Note**: Not suitable for Huffman compression

### Compression Performance

| File Type | Avg Compression | Performance |
|-----------|----------------|-------------|
| Text Files | 50-70% | Excellent |
| Source Code | 45-65% | Excellent |
| JSON/XML | 55-70% | Excellent |
| CSV Data | 40-60% | Good |
| PDF | 5-15% | Poor |
| Images | 0-5% | Very Poor |
| Videos | 0% | Not Recommended |

---

## Features

### Implemented Features
✓ Huffman encoding and decoding
✓ Text file optimization
✓ File type detection and warnings
✓ Compression statistics display
✓ User-friendly web interface
✓ File validation (magic number check)
✓ Error handling for corrupted files
✓ Support for all file types

### User Interface Features
✓ Drag-and-drop file upload
✓ Real-time file analysis
✓ Compression ratio visualization
✓ File type recommendations
✓ Detailed help documentation
✓ Professional design with dark theme

---

## Limitations

1. **Pre-compressed Files**: Files that are already compressed (JPG, PNG, ZIP, etc.) will not benefit from additional compression and may actually increase in size.

2. **Small Files**: Files under 1 KB may not compress well due to overhead from storing the Huffman tree.

3. **Random Data**: Files with uniformly distributed bytes (encrypted files, random data) achieve minimal compression.

4. **Memory Usage**: Large files (>100 MB) may require significant RAM for processing.

---

## Technical Decisions

### Why Python?
- Rich library ecosystem (Streamlit, bitarray)
- Easy to understand and maintain
- Good for academic projects
- Cross-platform compatibility

### Why Streamlit?
- Quick development of web interfaces
- No frontend coding required
- Built-in file upload/download
- Professional appearance

### Why bitarray?
- Efficient bit-level operations
- Memory-efficient storage
- Fast encoding/decoding
- Better than manual bit manipulation

---

## Future Enhancements

Possible improvements for future versions:
1. Add support for directory compression
2. Implement multi-threading for large files
3. Add compression level options
4. Create command-line interface version
5. Add file preview before decompression
6. Implement progress bars for large files
7. Add comparison with other algorithms (LZW, LZ77)

---

## References

1. Huffman, D. A. (1952). "A Method for the Construction of Minimum-Redundancy Codes"
2. Cormen, T. H., et al. "Introduction to Algorithms" - Chapter on Greedy Algorithms
3. Python bitarray documentation: https://pypi.org/project/bitarray/
4. Streamlit documentation: https://docs.streamlit.io/

---

## Conclusion

This project successfully demonstrates the implementation of Huffman encoding for file compression. The algorithm works efficiently for text-based files, achieving compression ratios of 50-70%. The user interface provides an intuitive way to compress and decompress files without technical knowledge.

The implementation follows standard software engineering practices with clean code structure, proper error handling, and comprehensive documentation. All project requirements have been met, including algorithm implementation, GUI development, and complexity analysis.

---

**Date**: November 2024  
**Version**: 1.0


---

## Algorithm Description

### Huffman Encoding
Huffman encoding is a lossless data compression algorithm that uses variable-length codes to represent characters. Characters that appear more frequently are assigned shorter codes, while less frequent characters receive longer codes.

**Key Steps:**
1. Calculate frequency of each byte in the input file
2. Build a binary tree where leaf nodes represent characters
3. Assign binary codes based on tree traversal (left=0, right=1)
4. Encode the file using generated codes
5. Store the tree structure for decompression

### Text Optimization
For text files, we apply preprocessing to improve compression:
- Replace common two-character sequences with single bytes
- Detect repetitive patterns (double spaces, common words)
- This gives an additional 10-15% compression improvement

---

## Complexity Analysis

### Time Complexity
**Compression**: O(n + k log k)
- n = size of input file in bytes
- k = number of unique bytes in the file
- Building frequency table: O(n)
- Building Huffman tree: O(k log k) due to heap operations
- Encoding: O(n)

**Decompression**: O(m)
- m = number of encoded bits
- Tree traversal for each bit: O(1)
- Total: O(m)

### Space Complexity
**Compression**: O(n + k)
- Storing input data: O(n)
- Huffman tree nodes: O(k)
- Encoding table: O(k)
- Encoded bits: O(n) in worst case

**Decompression**: O(k + n)
- Huffman tree: O(k)
- Decoded output: O(n)

---

## Implementation Details

### Files Structure
```
project/
│
├── README.md                 # This documentation
├── src/                      # Source code directory
│   ├── huffman_compressor.py # Core algorithm implementation
│   ├── app.py                # Streamlit user interface
│   └── requirements.txt      # Python dependencies
└── sample_files/             # Sample files for testing
```

### Core Components

#### HuffmanNode Class
Represents nodes in the Huffman tree. Each node stores:
- Character (for leaf nodes)
- Frequency count
- Left and right child pointers

#### HuffmanCompressor Class
Main class containing all compression/decompression logic:
- `build_frequency_table()` - Counts byte occurrences
- `build_huffman_tree()` - Creates the encoding tree
- `generate_codes()` - Produces binary codes for each byte
- `compress()` - Main compression function
- `decompress()` - Main decompression function

### File Format
Compressed files use the `.huff` extension and contain:
- Magic number (b'HUFF2024') for validation
- Huffman tree structure
- Encoded bit sequence
- Original file size
- Text optimization metadata

---

## Installation & Usage

### Requirements
- Python 3.7 or higher
- Streamlit 1.28+
- bitarray library

### Setup
```bash
# Install dependencies
pip install streamlit bitarray

# Run the application
streamlit run app.py
```

### Using the Application

#### Compression
1. Navigate to the "Compress" tab
2. Upload any file using the file picker
3. Click "Compress File" button
4. Download the compressed .huff file

#### Decompression
1. Navigate to the "Decompress" tab
2. Upload a .huff file
3. Click "Decompress File" button
4. Download the restored original file

---
### Compression Performance

| File Type | Avg Compression | Performance |
|-----------|----------------|-------------|
| Text Files | 50-70% | Excellent |
| Source Code | 45-65% | Excellent |
| JSON/XML | 55-70% | Excellent |
| CSV Data | 40-60% | Good |
| PDF | 5-15% | Poor |
| Images | 0-5% | Very Poor |
| Videos | 0% | Not Recommended |

---

## Features

### Implemented Features
✓ Huffman encoding and decoding
✓ Text file optimization
✓ File type detection and warnings
✓ Compression statistics display
✓ User-friendly web interface
✓ File validation (magic number check)
✓ Error handling for corrupted files
✓ Support for all file types

### User Interface Features
✓ Drag-and-drop file upload
✓ Real-time file analysis
✓ Compression ratio visualization
✓ File type recommendations
✓ Detailed help documentation
✓ Professional design with dark theme

---

## Limitations

1. **Pre-compressed Files**: Files that are already compressed (JPG, PNG, ZIP, etc.) will not benefit from additional compression and may actually increase in size.

2. **Small Files**: Files under 1 KB may not compress well due to overhead from storing the Huffman tree.

3. **Random Data**: Files with uniformly distributed bytes (encrypted files, random data) achieve minimal compression.

4. **Memory Usage**: Large files (>100 MB) may require significant RAM for processing.

---

## Technical Decisions

### Why Python?
- Rich library ecosystem (Streamlit, bitarray)
- Easy to understand and maintain
- Good for academic projects
- Cross-platform compatibility

### Why Streamlit?
- Quick development of web interfaces
- No frontend coding required
- Built-in file upload/download
- Professional appearance

### Why bitarray?
- Efficient bit-level operations
- Memory-efficient storage
- Fast encoding/decoding
- Better than manual bit manipulation

---

## Future Enhancements

Possible improvements for future versions:
1. Add support for directory compression
2. Implement multi-threading for large files
3. Add compression level options
4. Create command-line interface version
5. Add file preview before decompression
6. Implement progress bars for large files
7. Add comparison with other algorithms (LZW, LZ77)

---

## References

1. Huffman, D. A. (1952). "A Method for the Construction of Minimum-Redundancy Codes"
2. Cormen, T. H., et al. "Introduction to Algorithms" - Chapter on Greedy Algorithms
3. Python bitarray documentation: https://pypi.org/project/bitarray/
4. Streamlit documentation: https://docs.streamlit.io/

---

## Conclusion

This project successfully demonstrates the implementation of Huffman encoding for file compression. The algorithm works efficiently for text-based files, achieving compression ratios of 50-70%. The user interface provides an intuitive way to compress and decompress files without technical knowledge.

The implementation follows standard software engineering practices with clean code structure, proper error handling, and comprehensive documentation. All project requirements have been met, including algorithm implementation, GUI development, and complexity analysis.

---

**Date**: November 2024  
