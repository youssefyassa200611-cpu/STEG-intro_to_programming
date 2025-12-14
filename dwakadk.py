# --- Constants ---
# The delimiter is a unique 16-bit sequence to mark the end of the hidden message.
DELIMITER = '1111111111111110'
# Standard BMP header size in bytes (use when embedding into BMP pixel data)
BMP_HEADER_SIZE = 54
# The absolute path to save the encoded image. 
# Make sure "youssefyassa" is your correct username.
OUTPUT_FILE_PATH = "/Users/youssefyassa/Desktop/encoded.bmp"


def message_to_bits(message):
    """Converts a string message into a binary string and appends a delimiter."""
    bits = ""
    for char in message:
        # Convert character to ASCII code, then to an 8-bit binary string
        bits += format(ord(char), '08b')
    return bits + DELIMITER
def embed_message(image_path, message):
    """Hides the message bits into the LSBs of the image's pixel data."""
    try:
        with open(image_path, 'rb') as f:
            image_bytes = bytearray(f.read())
    except FileNotFoundError:
        print(f"Error: Image file not found at {image_path}")
        return

    message_bits = message_to_bits(message)
    bits_needed = len(message_bits)

    # Check available space after BMP header
    if bits_needed > (len(image_bytes) - BMP_HEADER_SIZE):
        print(f"Error: Message too long for the image. Needed {bits_needed} bits.")
        return

    # Core LSB Embedding Loop starting after the BMP header
    for i in range(bits_needed):
        # Get the i-th bit of the message (0 or 1)
        message_bit = int(message_bits[i])

        # Write into the byte after the BMP header
        byte_index = BMP_HEADER_SIZE + i
        # Clear LSB and set with message bit
        image_bytes[byte_index] = (image_bytes[byte_index] & 0xFE) | message_bit

    # Write the modified bytearray to the specified output path
    with open(OUTPUT_FILE_PATH, 'wb') as f:
        f.write(image_bytes)

    print(f"✅ Success! Message hidden and saved to {OUTPUT_FILE_PATH}")

    print(f"✅ Success! Message hidden and saved to {OUTPUT_FILE_PATH}")


def extract_message(image_path):
    """Extracts the hidden message bits from the LSBs of the image's pixel data."""
    print(f"Attempting to decode message from: {image_path}...")
    try:
        with open(image_path, 'rb') as f:
            image_bytes = bytearray(f.read())
    except FileNotFoundError:
        return f"Error: Encoded image file not found at {image_path}"

    extracted_bits = ""
    
    # Iterate through all bytes
    for byte in image_bytes:
        
        # Core LSB Extraction: Isolate the LSB (AND with 1 / 00000001)
        lsb = byte & 1
        extracted_bits += str(lsb)
        
        # Check for the delimiter
        if extracted_bits.endswith(DELIMITER):
            # Trim the delimiter from the end and stop reading
            extracted_bits = extracted_bits[:-len(DELIMITER)]
            break
            
    # Final checks before converting to text
    if not extracted_bits or len(extracted_bits) % 8 != 0:
        return "Error: Hidden message not found or corrupted (delimiter missing/message length error)."
    
    # Convert the binary string (8 bits at a time) back to text
    message = ""
    for i in range(0, len(extracted_bits), 8):
        byte_bits = extracted_bits[i:i+8]
        # Convert the 8-bit binary string to an integer, then to a character
        message += chr(int(byte_bits, 2))
        
    return f"🔑 Extracted Message:\n*** {message} ***"


# --- Main execution block ---
if __name__ == "__main__":
    
    print("\n--- Simple LSB Steganography Tool ---")
    
    mode = input("Select mode (E for Encode, D for Decode): ").upper()
    
    if mode == 'E':
        original_img = input("Enter the path to the original image file: ")
        secret_msg = input("Enter the secret message: ")
        embed_message(original_img, secret_msg)
        
    elif mode == 'D':
        # Default to the file saved on the Desktop for convenience
        encoded_img = input(f"Enter the path to the encoded image (default is {OUTPUT_FILE_PATH}): ")
        # If the user enters nothing, use the default path
        if not encoded_img:
            encoded_img = OUTPUT_FILE_PATH
            
        decoded_message = extract_message(encoded_img)
        print(decoded_message)
        
    else:
        print("Invalid mode selected. Please enter 'E' or 'D'.")