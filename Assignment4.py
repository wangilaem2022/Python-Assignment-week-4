
#File Handling and Exception Handling Assignment
def process_file_with_error_handling():
    """
    Reads a file, modifies its content, and writes the modified content to a new file.
    Includes error handling for file not found or unreadable files.
    """
    input_filename = input("Enter the name of the input file: ")
    output_filename = "modified_" + input_filename

    try:
        # Read the content of the input file
        with open(input_filename, 'r') as infile:
            content = infile.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Write the modified content to a new file
        with open(output_filename, 'w') as outfile:
            outfile.write(modified_content)

        print(f"File '{input_filename}' successfully read and modified.")
        print(f"Modified content written to '{output_filename}'.")

    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' was not found.")
    except IOError as e:
        print(f"Error: Could not read or write to the file '{input_filename}'. Details: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    process_file_with_error_handling()