def read_file(filename):
    try:
        with open(filename, 'r') as file:
            content = file.read()
            print(f"\n✅ Successfully read '{filename}'\n")
            return content
    except FileNotFoundError:
        print(f"❌ Error: The file '{filename}' was not found.")
    except IOError:
        print(f"❌ Error: Could not read the file '{filename}'.")
    return None

def write_file(filename, content):
    try:
        with open(filename, 'w') as file:
            file.write(content)
            print(f"✅ Modified content saved to '{filename}'")
    except IOError:
        print(f"❌ Error: Could not write to the file '{filename}'.")

def main():
    while True:
        input_filename = input("📂 Enter the name of the file to read: ").strip()
        content = read_file(input_filename)
        if content is not None:
            break  # exit loop if file was successfully read

    # Modify the content (for example: make it uppercase)
    modified_content = content.upper()

    # Create output filename
    output_filename = f"modified_{input_filename}"
    write_file(output_filename, modified_content)

if __name__ == "__main__":
    main()
