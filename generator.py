import os
from langchain_ollama import ChatOllama
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# --- 1. Document Loading and Splitting ---
def load_and_split_documents(file_path):
    """Loads a document from a file path and splits it into chunks."""
    if file_path.endswith(".pdf"):
        loader = PyPDFLoader(file_path)
    elif file_path.endswith(".txt"):
        loader = TextLoader(file_path)
    else:
        raise ValueError("Unsupported file type. Only .txt and .pdf are supported.")

    documents = loader.load()

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    docs = text_splitter.split_documents(documents)
    print(f"✅ Split document into {len(docs)} chunks.")
    return docs


# --- 2. Embedding and Vector Store Creation ---
def create_vector_store(docs):
    """Creates a Chroma vector store from a list of document chunks."""
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vector_store = Chroma.from_documents(documents=docs, embedding=embeddings)
    print("✅ Vector store created successfully.")
    return vector_store


# --- 3. RAG Chain Setup ---
def setup_rag_chain(vector_store):
    """Sets up the RAG chain for question generation."""
    
    # Define local LLM via Ollama
    llm = ChatOllama(model="llama3", temperature=0.7)

    # Create retriever
    retriever = vector_store.as_retriever(search_kwargs={"k": 4})

    # Prompt template
    template = """
    You are an expert examiner. Your task is to create a question paper based on the provided context.

    Instructions:
    1. Generate exactly {num_questions} questions.
    2. The questions should be of the following types: {question_types}.
    3. Strictly use the provided context below to generate the questions. Do not use any external knowledge.
    4. Format the output clearly, with each question numbered. For multiple-choice questions, provide 4 options labeled A, B, C, D and indicate the correct answer.

    Context:
    {context}

    Generate the Question Paper now:
    """
    prompt = PromptTemplate(
        input_variables=["context", "num_questions", "question_types"],
        template=template
    )

    # Define RAG chain
    rag_chain = (
        {
            "context": retriever | (lambda docs: "\n\n".join([d.page_content for d in docs])),
            "num_questions": RunnablePassthrough(),
            "question_types": RunnablePassthrough()
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    return rag_chain


# --- 4. Main Execution ---
if _name_ == "_main_":
    source_dir = "source_documents"

    try:
        available_files = [f for f in os.listdir(source_dir) if os.path.isfile(os.path.join(source_dir, f))]
        if not available_files:
            print(f"❌ No documents found in '{source_dir}'. Please add .pdf or .txt files and try again.")
            exit()
    except FileNotFoundError:
        print(f"❌ The directory '{source_dir}' was not found. Please create it.")
        exit()

    print("\n--- Available Source Documents ---")
    for i, filename in enumerate(available_files):
        print(f"  {i + 1}. {filename}")
    print("---------------------------------")

    while True:
        try:
            choice = int(input("Enter the number of the document you want to use: "))
            if 1 <= choice <= len(available_files):
                break
            else:
                print("Invalid number. Try again.")
        except ValueError:
            print("Please enter a valid number.")

    chosen_filename = available_files[choice - 1]
    FILE_PATH = os.path.join(source_dir, chosen_filename)
    print(f"\n✅ You selected: {chosen_filename}")

    NUM_QUESTIONS = input("➡ Enter total number of questions to generate: ")
    QUESTION_TYPES = input("➡ Describe question types (e.g., '5 MCQ, 2 Short Answer'): ")

    print("\n--- Starting Question Paper Generation ---")

    document_chunks = load_and_split_documents(FILE_PATH)

    print("\nCreating embeddings and vector store... (This may take a moment)")
    vector_store = create_vector_store(document_chunks)

    rag_chain = setup_rag_chain(vector_store)

    print("\n--- Generating Questions ---")
    question_paper = rag_chain.invoke({
        "num_questions": NUM_QUESTIONS,
        "question_types": QUESTION_TYPES
    })

    print("\n\n--- 📝 Generated Question Paper ---")
    print(question_paper)
    print("\n--- ✅ End of Process ---")