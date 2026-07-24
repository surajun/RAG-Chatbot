import os

def save_uploaded_pdf(uploaded_file):

    os.makedirs("documents", exist_ok=True)

    file_path = os.path.join(
        "documents",
        uploaded_file.name
    )

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return file_path