import streamlit as st
import whisper
import os

st.set_page_config(page_title="Hinglish Transcriber", page_icon="📝")
st.title("📝 Audio to Hinglish Captions")
st.subheader("Timestamps ke saath Transcription")

# Load model
@st.cache_resource
def load_model():
    # Aapka GTX 1650 'small' model bhi handle kar sakta hai jo 'base' se zyada accurate hai
    return whisper.load_model("base")

model = load_model()

uploaded_file = st.file_uploader("Apni audio file upload karein (.mp3, .wav)", type=["mp3", "wav"])

if uploaded_file is not None:
    # Save file temporary
    temp_file = "temp_audio.mp3"
    with open(temp_file, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    st.audio(uploaded_file)

    if st.button("Generate Captions"):
        with st.spinner("AI audio sun raha hai aur Hinglish mein likh raha hai..."):
            try:
                # EDITED LINE: Forced language to 'hi' and added a stronger Hinglish prompt
                result = model.transcribe(
                    temp_file, 
                    language="hi", 
                    initial_prompt="Namaste, ye ek Hinglish video hai. Isme Hindi words ko English script mein likhna hai jaise: 'kaise ho', 'main theek hoon', 'channel ko subscribe karein'."
                )

                st.success("Transcription Complete!")
                
                st.write("### Output with Timestamps:")
                
                full_text = ""
                for segment in result['segments']:
                    start = round(segment['start'], 2)
                    end = round(segment['end'], 2)
                    text = segment['text']
                    
                    # Timestamp format: [0.0s - 5.0s] Text
                    timestamp_line = f"**[{start}s - {end}s]** {text}"
                    st.markdown(timestamp_line)
                    full_text += f"[{start} - {end}] {text}\n"

                # Download option
                st.download_button(label="Download Captions (.txt)", data=full_text, file_name="captions.txt")
            
            except Exception as e:
                st.error(f"Error: {e}")
            
            finally:
                # Clean up temp file safely inside the button logic
                if os.path.exists(temp_file):
                    os.remove(temp_file)

st.info("Tip: Agar transcription abhi bhi Urdu mein aaye, toh ek baar prompt mein kuch aur Hinglish words badha dein.")