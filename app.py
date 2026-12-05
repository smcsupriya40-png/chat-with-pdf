
from pypdf import PdfReader

# ==================================
# CHAT WITH PDF - MAIN PROGRAM
# ==================================

print("=" * 45)
print("       WELCOME TO CHAT WITH PDF")
print("=" * 45)

# STEP 1: Read the PDF
pdf_file = "sample.pdf"

try:
    reader = PdfReader(pdf_file)

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    print("\nPDF successfully loaded!")
    print("Total pages:", len(reader.pages))

except FileNotFoundError:
    print("Error: sample.pdf was not found!")
    print("Keep sample.pdf in the same folder as app.py")
    exit()

# STEP 2: Divide text into chunks
chunk_size = 500
chunks = []

for i in range(0, len(text), chunk_size):
    chunks.append(text[i:i + chunk_size])

print("Total chunks:", len(chunks))

# STEP 3: Ask questions
print("\nYou can now ask questions about your PDF.")
print("Type 'exit' to close the program.")

while True:

    question = input("\nYour question: ").strip()

    if question.lower() == "exit":
        print("Thank you for using Chat with PDF!")
        break

    if not question:
        print("Please enter a question.")
        continue

    # STEP 4: Search for matching words
    question_words = question.lower().split()

    best_chunk = ""
    best_score = 0

    for chunk in chunks:

        score = 0
        chunk_text = chunk.lower()

        for word in question_words:

            word = word.strip(".,?!:;")

            if len(word) > 2 and word in chunk_text:
                score += 1

        if score > best_score:
            best_score = score
            best_chunk = chunk

    # STEP 5: Display the result
    if best_score > 0:
        print("\nRelevant information from your PDF:")
        print("-" * 45)
        print(best_chunk)
        print("-" * 45)

    else:
        print("Sorry, no matching information was found.")
