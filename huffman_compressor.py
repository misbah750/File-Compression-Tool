"""
Huffman Compression Algorithm
Backend logic for file compression and decompression
Time Complexity: O(n + k log k) where n is file size, k is unique bytes
Space Complexity: O(n + k)
"""

import heapq
from collections import Counter
import pickle
from bitarray import bitarray


class HuffmanNode:
    """Node structure for Huffman Tree"""
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None
    
    def __lt__(self, other):
        return self.freq < other.freq


class HuffmanCompressor:
    """Huffman Encoding Compression Algorithm with Text Optimization"""
    
    def __init__(self):
        self.huffman_codes = {}
        self.root = None
        self.is_text = False
    
    def is_text_file(self, data):
        """Check if file is text-based for optimization"""
        try:
            sample = data[:1024] if len(data) > 1024 else data
            sample.decode('utf-8')
            
            printable_count = sum(1 for byte in sample if 32 <= byte <= 126 or byte in [9, 10, 13])
            ratio = printable_count / len(sample)
            
            return ratio > 0.85
        except:
            return False
    
    def preprocess_text(self, data):
        """Optimize text data before compression by replacing common patterns"""
        try:
            text = data.decode('utf-8')
            
            replacements = {
                '  ': '\x01',
                '\r\n': '\x02',
                'the ': '\x03',
                'and ': '\x04',
                ' the': '\x05',
                ' and': '\x06',
                'ing ': '\x07',
                'tion': '\x08',
            }
            
            for pattern, replacement in replacements.items():
                text = text.replace(pattern, replacement)
            
            return text.encode('utf-8'), replacements
        except:
            return data, {}
    
    def postprocess_text(self, data, replacements):
        """Restore original text after decompression"""
        try:
            text = data.decode('utf-8')
            
            for pattern, replacement in replacements.items():
                text = text.replace(replacement, pattern)
            
            return text.encode('utf-8')
        except:
            return data
    
    def build_frequency_table(self, data):
        """Build frequency table from input data"""
        return Counter(data)
    
    def build_huffman_tree(self, freq_table):
        """Build Huffman Tree using min-heap"""
        if not freq_table:
            return None
        
        heap = [HuffmanNode(char, freq) for char, freq in freq_table.items()]
        heapq.heapify(heap)
        
        while len(heap) > 1:
            left = heapq.heappop(heap)
            right = heapq.heappop(heap)
            
            merged = HuffmanNode(None, left.freq + right.freq)
            merged.left = left
            merged.right = right
            
            heapq.heappush(heap, merged)
        
        return heap[0]
    
    def generate_codes(self, node, code=""):
        """Generate Huffman codes using DFS"""
        if node is None:
            return
        
        if node.char is not None:
            self.huffman_codes[node.char] = code
            return
        
        self.generate_codes(node.left, code + "0")
        self.generate_codes(node.right, code + "1")
    
    def compress(self, input_file_path):
        """Compress file using Huffman encoding with text optimization"""
        with open(input_file_path, 'rb') as f:
            data = f.read()
        
        if not data:
            raise ValueError("Input file is empty")
        
        self.is_text = self.is_text_file(data)
        replacements = {}
        
        if self.is_text:
            data, replacements = self.preprocess_text(data)
        
        freq_table = self.build_frequency_table(data)
        self.root = self.build_huffman_tree(freq_table)
        
        self.huffman_codes = {}
        self.generate_codes(self.root)
        
        encoded_bits = bitarray()
        for byte in data:
            encoded_bits.extend(self.huffman_codes[byte])
        
        compressed_data = {
            'encoded_bits': encoded_bits,
            'huffman_tree': self.root,
            'original_size': len(data),
            'magic_number': b'HUFF2024',
            'version': 1,
            'is_text': self.is_text,
            'replacements': replacements
        }
        
        compressed_size = len(encoded_bits) // 8 + 1
        return compressed_data, len(data), compressed_size
    
    def save_compressed(self, compressed_data, output_path):
        """Save compressed data to file"""
        with open(output_path, 'wb') as f:
            pickle.dump(compressed_data, f)
    
    def decompress(self, compressed_file_path):
        """Decompress file using Huffman decoding with validation"""
        try:
            with open(compressed_file_path, 'rb') as f:
                compressed_data = pickle.load(f)
        except (pickle.UnpicklingError, EOFError, AttributeError):
            raise ValueError("Invalid file format. This file cannot be read as a compressed file.")
        except Exception as e:
            raise ValueError(f"Error reading file: {str(e)}")
        
        if not isinstance(compressed_data, dict):
            raise ValueError("Invalid file structure. This file was not compressed by this tool.")
        
        if compressed_data.get('magic_number') != b'HUFF2024':
            raise ValueError("Invalid file format. This file was not compressed by this tool.")
        
        required_fields = ['encoded_bits', 'huffman_tree', 'original_size']
        for field in required_fields:
            if field not in compressed_data:
                raise ValueError(f"Corrupted file: Missing {field}. This file was not properly compressed.")
        
        encoded_bits = compressed_data['encoded_bits']
        self.root = compressed_data['huffman_tree']
        original_size = compressed_data['original_size']
        self.is_text = compressed_data.get('is_text', False)
        replacements = compressed_data.get('replacements', {})
        
        if self.root is None:
            raise ValueError("Invalid Huffman tree. File may be corrupted.")
        
        decoded_data = bytearray()
        current_node = self.root
        
        for bit in encoded_bits:
            if bit:
                current_node = current_node.right
            else:
                current_node = current_node.left
            
            if current_node is None:
                raise ValueError("Corrupted data: Invalid tree traversal.")
            
            if current_node.char is not None:
                decoded_data.append(current_node.char)
                current_node = self.root
                
                if len(decoded_data) == original_size:
                    break
        
        result = bytes(decoded_data)
        
        if self.is_text and replacements:
            result = self.postprocess_text(result, replacements)
        
        return result
    
    def save_decompressed(self, data, output_path):
        """Save decompressed data to file"""
        with open(output_path, 'wb') as f:
            f.write(data)