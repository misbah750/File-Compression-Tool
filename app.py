"""
Huffman File Compressor - Streamlit Frontend
Beautiful UI for file compression and decompression
"""

import streamlit as st
import os
from huffman_compressor import HuffmanCompressor


def check_file_type(filename):
    """Check if file is suitable for compression"""
    # Pre-compressed formats
    compressed_formats = {
        'image': ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp'],
        'video': ['.mp4', '.avi', '.mkv', '.mov', '.wmv'],
        'audio': ['.mp3', '.aac', '.ogg', '.flac', '.wav'],
        'archive': ['.zip', '.rar', '.7z', '.gz', '.tar', '.bz2'],
        'document': ['.pdf', '.docx', '.xlsx', '.pptx']
    }
    
    # Good formats for compression
    good_formats = ['.txt', '.csv', '.log', '.html', '.css', '.js', '.py', 
                   '.java', '.cpp', '.c', '.h', '.json', '.xml', '.sql', '.md']
    
    ext = os.path.splitext(filename)[1].lower()
    
    for category, extensions in compressed_formats.items():
        if ext in extensions:
            return 'pre_compressed', category
    
    if ext in good_formats:
        return 'optimal', 'text'
    
    return 'unknown', 'unknown'


def format_bytes(bytes_size):
    """Format bytes to human readable format"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if bytes_size < 1024.0:
            return f"{bytes_size:.2f} {unit}"
        bytes_size /= 1024.0
    return f"{bytes_size:.2f} TB"


def main():
    st.set_page_config(
        page_title="Huffman Compressor",
        page_icon="🗜️",
        layout="wide",
        initial_sidebar_state="collapsed"
    )
    
    # Custom CSS for advanced UI
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
        
        * {
            font-family: 'Poppins', sans-serif;
        }
        
        .main {
            background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
        }
        .stApp {
            background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
        }
        
        .metric-card {
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.2);
            padding: 1rem;
            border-radius: 10px;
            color: white;
            text-align: center;
            box-shadow: 0 4px 15px rgba(0,0,0,0.3);
            transition: transform 0.3s ease;
        }
        
        .metric-card:hover {
            transform: translateY(-5px);
        }
        
        .metric-card h4 {
            font-size: 0.85rem;
            margin: 0;
            opacity: 0.8;
            font-weight: 400;
        }
        
        .metric-card h2 {
            font-size: 1.5rem;
            margin: 0.3rem 0;
            font-weight: 700;
        }
        
        .metric-card p {
            font-size: 0.75rem;
            margin: 0;
            opacity: 0.7;
        }
        
        .success-box {
            background: linear-gradient(135deg, #56ab2f 0%, #a8e063 100%);
            padding: 1rem;
            border-radius: 10px;
            color: white;
            margin: 0.8rem 0;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        }
        
        .success-box h3 {
            font-size: 1.1rem;
            margin: 0;
            font-weight: 600;
        }
        
        .success-box h2 {
            font-size: 1.3rem;
            margin: 0;
            font-weight: 700;
        }
        
        .success-box p {
            font-size: 0.85rem;
            margin: 0.3rem 0 0 0;
        }
        
        .warning-box {
            background: linear-gradient(135deg, #f12711 0%, #f5af19 100%);
            padding: 1rem;
            border-radius: 10px;
            color: white;
            margin: 0.8rem 0;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        }
        
        .warning-box h3 {
            font-size: 1.1rem;
            margin: 0;
            font-weight: 600;
        }
        
        .warning-box p {
            font-size: 0.85rem;
            margin: 0.3rem 0 0 0;
        }
        
        .error-box {
            background: linear-gradient(135deg, #eb3349 0%, #f45c43 100%);
            padding: 1rem;
            border-radius: 10px;
            color: white;
            margin: 0.8rem 0;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        }
        
        .error-box h3 {
            font-size: 1.1rem;
            margin: 0;
            font-weight: 600;
        }
        
        .error-box p {
            font-size: 0.85rem;
            margin: 0.3rem 0 0 0;
        }
        
        .error-box ul {
            font-size: 0.8rem;
        }
        
        .file-card {
            background: rgba(255, 255, 255, 0.95);
            padding: 1rem;
            border-radius: 10px;
            margin: 0.8rem 0;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        }
        
        .file-card h3 {
            color: #2c5364;
            margin: 0;
            font-size: 1.1rem;
            font-weight: 600;
        }
        
        .file-card p {
            color: #666;
            margin: 0.3rem 0 0 0;
            font-size: 0.85rem;
        }
        
        h1 {
            color: white !important;
            text-align: center;
            font-size: 2.8rem !important;
            font-weight: 800 !important;
            margin-bottom: 0.3rem !important;
            text-shadow: 2px 2px 8px rgba(0,0,0,0.5);
            letter-spacing: 1px;
        }
        
        .subtitle {
            color: rgba(255, 255, 255, 0.9);
            text-align: center;
            font-size: 1.1rem;
            margin-bottom: 1.5rem;
            font-weight: 300;
        }
        
        .stTabs [data-baseweb="tab-list"] {
            gap: 1rem;
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            border-radius: 12px;
            padding: 0.4rem;
            border: 1px solid rgba(255, 255, 255, 0.2);
        }
        
        .stTabs [data-baseweb="tab"] {
            border-radius: 8px;
            padding: 0.6rem 1.5rem;
            font-weight: 600;
            color: white;
        }
        
        .stTabs [data-baseweb="tab"][aria-selected="true"] {
            background: rgba(255, 255, 255, 0.2);
        }
        
        /* File uploader styling */
        .stFileUploader {
            background: rgba(255, 255, 255, 0.05);
            border-radius: 10px;
            padding: 1rem;
        }
        
        /* Button styling */
        .stButton button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            font-weight: 600;
            border: none;
            border-radius: 8px;
            padding: 0.6rem 2rem;
            transition: all 0.3s ease;
        }
        
        .stButton button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(0,0,0,0.3);
        }
        
        /* Expander styling */
        .streamlit-expanderHeader {
            background: rgba(255, 255, 255, 0.1);
            border-radius: 8px;
            color: white !important;
            font-weight: 600;
        }
        
        .streamlit-expanderContent {
            background: rgba(255, 255, 255, 0.05);
            border-radius: 8px;
            color: white;
        }
        
        .footer {
            text-align: center;
            color: rgba(255, 255, 255, 0.7);
            padding: 2rem;
            font-size: 0.9rem;
        }
        </style>
    """, unsafe_allow_html=True)
    
    # Header with custom logo
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
            <div style='text-align: center; margin-bottom: 1rem;'>
                <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                            width: 120px; height: 120px; border-radius: 50%;
                            margin: 0 auto 1rem auto; display: flex; align-items: center;
                            justify-content: center; box-shadow: 0 8px 32px rgba(0,0,0,0.4);
                            border: 3px solid rgba(255,255,255,0.3);'>
                    <span style='font-size: 4rem;'>🗜️</span>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<h1>HUFFMAN COMPRESSOR</h1>", unsafe_allow_html=True)
    st.markdown("<p class='subtitle'>Advanced File Compression with Huffman Encoding Algorithm</p>", unsafe_allow_html=True)
    
    # Main interface
    tab1, tab2, tab3 = st.tabs(["📦 Compress", "📂 Decompress", "📚 File Manager"])
    
    with tab1:
        st.markdown("<br>", unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            uploaded_file = st.file_uploader(
                "Choose a file to compress",
                type=None,
                key="compress_upload",
                help="Upload any file - we'll analyze if it's suitable for compression"
            )
            
            if uploaded_file:
                file_content = uploaded_file.read()
                file_type, category = check_file_type(uploaded_file.name)
                
                # File info card
                st.markdown(f"""
                    <div class='file-card'>
                        <h3>📄 {uploaded_file.name}</h3>
                        <p>Size: {format_bytes(len(file_content))} • Type: {category.title() if category != 'unknown' else 'Unknown'}</p>
                    </div>
                """, unsafe_allow_html=True)
                
                # Warning for pre-compressed files
                if file_type == 'pre_compressed':
                    st.markdown(f"""
                        <div class='warning-box'>
                            <h3>⚠️ Pre-Compressed File</h3>
                            <p>This {category} file is already compressed. Huffman encoding may not provide additional benefits.</p>
                        </div>
                    """, unsafe_allow_html=True)
                elif file_type == 'optimal':
                    st.markdown("""
                        <div class='success-box'>
                            <h3>✅ Optimal for Compression</h3>
                            <p>This file type is perfect for Huffman encoding. Expect excellent compression!</p>
                        </div>
                    """, unsafe_allow_html=True)
                
                # Reset file pointer
                uploaded_file.seek(0)
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                # Compress button
                col1, col2, col3 = st.columns([1, 1, 1])
                with col2:
                    compress_btn = st.button("🗜️ Compress File", type="primary", use_container_width=True, key="compress_btn")
                
                if compress_btn:
                    with st.spinner("Compressing..."):
                        try:
                            # Save uploaded file temporarily
                            temp_input = f"temp_input_{uploaded_file.name}"
                            with open(temp_input, 'wb') as f:
                                f.write(file_content)
                            
                            # Compress
                            compressor = HuffmanCompressor()
                            compressed_data, original_size, compressed_size = compressor.compress(temp_input)
                            
                            # Save compressed file
                            output_file = f"{uploaded_file.name}.huff"
                            compressor.save_compressed(compressed_data, output_file)
                            
                            # Calculate metrics
                            compression_ratio = (1 - compressed_size / original_size) * 100
                            space_saved = original_size - compressed_size
                            
                            # Success message
                            st.markdown("""
                                <div class='success-box'>
                                    <h2>🎉 Compression Complete!</h2>
                                </div>
                            """, unsafe_allow_html=True)
                            
                            # Metrics in cards
                            col1, col2, col3 = st.columns(3)
                            
                            with col1:
                                st.markdown(f"""
                                    <div class='metric-card'>
                                        <h4>Original Size</h4>
                                        <h2>{format_bytes(original_size)}</h2>
                                    </div>
                                """, unsafe_allow_html=True)
                            
                            with col2:
                                st.markdown(f"""
                                    <div class='metric-card'>
                                        <h4>Compressed Size</h4>
                                        <h2>{format_bytes(compressed_size)}</h2>
                                    </div>
                                """, unsafe_allow_html=True)
                            
                            with col3:
                                st.markdown(f"""
                                    <div class='metric-card'>
                                        <h4>Space Saved</h4>
                                        <h2>{compression_ratio:.1f}%</h2>
                                        <p>{format_bytes(space_saved)}</p>
                                    </div>
                                """, unsafe_allow_html=True)
                            
                            st.markdown("<br>", unsafe_allow_html=True)
                            
                            # Download button
                            with open(output_file, 'rb') as f:
                                col1, col2, col3 = st.columns([1, 1, 1])
                                with col2:
                                    st.download_button(
                                        label="⬇️ Download Compressed File",
                                        data=f.read(),
                                        file_name=output_file,
                                        mime="application/octet-stream",
                                        use_container_width=True
                                    )
                            
                            # Cleanup
                            os.remove(temp_input)
                            os.remove(output_file)
                            
                        except Exception as e:
                            st.markdown(f"""
                                <div class='error-box'>
                                    <h3>❌ Compression Failed</h3>
                                    <p>{str(e)}</p>
                                </div>
                            """, unsafe_allow_html=True)
    
    with tab2:
        st.markdown("<br>", unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            compressed_file = st.file_uploader(
                "Choose a .huff file to decompress",
                type=['huff'],
                key="decompress_upload",
                help="Only files compressed by this tool are supported"
            )
            
            if compressed_file:
                file_size = len(compressed_file.read())
                compressed_file.seek(0)
                
                st.markdown(f"""
                    <div class='file-card'>
                        <h3>📦 {compressed_file.name}</h3>
                        <p>Size: {format_bytes(file_size)}</p>
                    </div>
                """, unsafe_allow_html=True)
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                col1, col2, col3 = st.columns([1, 1, 1])
                with col2:
                    decompress_btn = st.button("📂 Decompress File", type="primary", use_container_width=True, key="decompress_btn")
                
                if decompress_btn:
                    with st.spinner("Decompressing..."):
                        try:
                            # Save uploaded file temporarily
                            temp_compressed = "temp_compressed.huff"
                            with open(temp_compressed, 'wb') as f:
                                f.write(compressed_file.read())
                            
                            # Decompress
                            compressor = HuffmanCompressor()
                            decompressed_data = compressor.decompress(temp_compressed)
                            
                            # Generate output filename
                            output_name = compressed_file.name.replace('.huff', '')
                            if output_name == compressed_file.name or not output_name:
                                output_name = "decompressed_file"
                            
                            # Success message
                            st.markdown("""
                                <div class='success-box'>
                                    <h2>🎉 Decompression Complete!</h2>
                                </div>
                            """, unsafe_allow_html=True)
                            
                            # Show decompressed size
                            col1, col2, col3 = st.columns([1, 1, 1])
                            with col2:
                                st.markdown(f"""
                                    <div class='metric-card'>
                                        <h4>Restored Size</h4>
                                        <h2>{format_bytes(len(decompressed_data))}</h2>
                                    </div>
                                """, unsafe_allow_html=True)
                            
                            st.markdown("<br>", unsafe_allow_html=True)
                            
                            # Download button
                            col1, col2, col3 = st.columns([1, 1, 1])
                            with col2:
                                st.download_button(
                                    label="⬇️ Download Original File",
                                    data=decompressed_data,
                                    file_name=output_name,
                                    mime="application/octet-stream",
                                    use_container_width=True
                                )
                            
                            # Cleanup
                            os.remove(temp_compressed)
                            
                        except ValueError as e:
                            error_msg = str(e)
                            st.markdown(f"""
                                <div class='error-box'>
                                    <h3>❌ Decompression Failed</h3>
                                    <p>{error_msg}</p>
                                    <p style='margin-top: 0.5rem;'>Ensure the file was compressed by this tool and is not corrupted.</p>
                                </div>
                            """, unsafe_allow_html=True)
                        except Exception as e:
                            st.markdown(f"""
                                <div class='error-box'>
                                    <h3>❌ Unexpected Error</h3>
                                    <p>{str(e)}</p>
                                </div>
                            """, unsafe_allow_html=True)
    
    with tab3:
        st.markdown("<br>", unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            st.markdown("""
                <div class='file-card'>
                    <h3>📚 Supported File Types</h3>
                </div>
            """, unsafe_allow_html=True)
            
            with st.expander("✅ Optimal File Types (High Compression)", expanded=True):
                st.markdown("""
                - **Text Files**: .txt, .log, .csv, .md
                - **Source Code**: .py, .java, .cpp, .c, .js, .html, .css
                - **Data Files**: .json, .xml, .sql
                - **Expected Compression**: 50-70%
                """)
            
            with st.expander("⚠️ Pre-Compressed Files (Low/No Compression)"):
                st.markdown("""
                - **Images**: .jpg, .png, .gif, .webp
                - **Videos**: .mp4, .avi, .mkv, .mov
                - **Audio**: .mp3, .aac, .ogg, .flac
                - **Archives**: .zip, .rar, .7z, .gz
                - **Documents**: .pdf, .docx, .xlsx, .pptx
                - **Expected Compression**: 0-10% (may increase size)
                """)
            
        
            
            with st.expander("🔒 File Security & Privacy"):
                st.markdown("""
                - All processing happens **locally** in your browser
                - Files are **not uploaded** to any server
                - Temporary files are **automatically deleted** after processing
                - Compressed files use a **unique format** (.huff) with validation
                - Only files compressed by this tool can be decompressed
                """)
    
    # Footer
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
        <div class='footer'>
            <p><strong>Huffman Compression Tool</strong></p>
            <p>Developed for Data Structures & Algorithms Design Project</p>
            <p>Using Advanced Huffman Encoding with Text Optimization</p>
        </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()