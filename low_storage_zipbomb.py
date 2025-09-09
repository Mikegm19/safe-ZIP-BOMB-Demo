import os
import zipfile

# Step 1: Create a large dummy file filled with zeros
# We'll make a 10 MB file (10 * 1024 * 1024 bytes)
dummy_filename = "bigfile.txt"
with open(dummy_filename, "wb") as f:
    f.write(b"0" * 10 * 1024 * 1024)  # 10 MB of zeros

print(f"Created {dummy_filename} ({os.path.getsize(dummy_filename)} bytes)")

# Step 2: Compress the dummy file into a ZIP
zip_filename = "smallbomb.zip"
with zipfile.ZipFile(zip_filename, "w", compression=zipfile.ZIP_DEFLATED) as zf:
    zf.write(dummy_filename)

print(f"Created {zip_filename} ({os.path.getsize(zip_filename)} bytes)")

# Step 3: Extract the file back from the ZIP to see the expansion
extract_folder = "unzipped"
os.makedirs(extract_folder, exist_ok=True)

with zipfile.ZipFile(zip_filename, "r") as zf:
    zf.extractall(extract_folder)

extracted_file = os.path.join(extract_folder, dummy_filename)
print(f"Extracted file size: {os.path.getsize(extracted_file)} bytes")

# Cleanup note:
print("\nDemo complete! You now have:")
print(f"- Original file: {dummy_filename}")
print(f"- Compressed 'bomb': {zip_filename}")
print(f"- Extracted copy inside '{extract_folder}/'")
