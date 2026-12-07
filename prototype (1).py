import tkinter as tk
from tkinter import messagebox, filedialog
import os #for file name display and handling file paths
import pymupdf #extract text from PDF files
from google import genai #Gemini API

#~~~~~-GEMINI API KEY-~~~~~
GEMINI_API_KEY = "" #replace the inside of the "" with your key
#~~~~~-GEMINI API KEY-~~~~~

#   -MAIN WINDOW SETUP-
main_window = tk.Tk()
main_window.title("LECTURE SUMMARIZER")
main_window.geometry("800x800")
main_window.resizable(width=False, height = False)

sel_file = None #store path of selected file
client = None #store Gemini client

#~~~~~-GEMINI CONNECTION~~~~~
def gemini():
    global client

    if not GEMINI_API_KEY.strip(): #check if there's a key
        messagebox.showerror("GEMINI KEY ERROR", "ENTER YOUR GEMINI KEY")
        return False #client could not initialize

    try:
        client = genai.Client(api_key = GEMINI_API_KEY.strip())
        return True #declares the Gemini client initialized

    except Exception as e:
        messagebox.showerror("CONNECTION ERROR", str(e)) #show specific error message
        return False
#~~~~~-GEMINI CONNECTION~~~~~

#   -FILE HANDLING-
# ~PDF~
def extract_pdf(file_path):
    lecture_input = "" #hold extracted lecture content
    doc = pymupdf.open(file_path) #PyMuPDF opens PDF

    try:
        for page in doc: #iterate though the doc pages
            lecture_input += page.get_text() + "\n" #get current page text. newline represents new page
    finally:
        doc.close() #close PDF
    return lecture_input #return the lecture content when function is called

# ~Plain Text~
def extract_txt(file_path):
    with open(file_path, "r", encoding = "utf-8") as file: #close file after reading plain text
        lecture_input = file.read() #read text and store in lecture_input
    return lecture_input #return lecture content

# ~File Type~
def extract_file(file_path):
    file_type = os.path.splitext(file_path)[1].lower() #take file type and put in lowercase

    if file_type == ".pdf":
        return extract_pdf(file_path)

    elif file_type == ".txt":
        return extract_txt(file_path)

    else:
        raise ValueError("File type must be a PDF or TXT!")

#   -FUNCTIONS-
# ~Upload~
def upload():
    global sel_file

    file_path = filedialog.askopenfilename(filetypes = [("Lecture Files", "*.pdf *.txt"), ("PDF Files", "*.pdf"), ("Text Files", "*.txt")])

    if file_path != "":
        sel_file = file_path #selected file's full path
        filename = os.path.basename(file_path)  #gets filename
        filename_l.config(text = filename) #set filename on label
        summ_txt.config(state = "normal")
        summ_txt.delete("1.0", tk.END)
        summ_txt.config(state = "disabled")

# ~Summarize~
def summarize():
    if sel_file is None:
        messagebox.showwarning("EMPTY", "File not selected")
        return

    if not gemini(): #check if gemini was initialized
        return

    #clear old summary before making new one
    summ_txt.config(state = "normal")
    summ_txt.delete("1.0", tk.END)
    summ_txt.config(state = "disabled")

    try:
        summ_btn.config(state="disabled", text="LOADING")  # btn disabled while processing
        main_window.update_idletasks()
        lecture_input = extract_file(sel_file)

        if not lecture_input.strip(): #check for empty file
            messagebox.showerror("NO CONTENT", "File does not contain any text")
            return

        #GEMINI PROMPT
        prompt = f"""
        Summarize my notes as if you were my professional tutor.
        Follow these guidelines:
        - Make the main topics distinguishable.
        - Place the concepts in bullet points below its corresponding topic.
        - Make the key concepts easy to digest/study.
        - Note important terminology/vocabulary and make a section of words to pay attention to with easy to understand definitions,
        this should be in bullet points as well under a section titled "Terminologies and Vocab:"
        -Do not invent information, strictly cover the topics I have, do not go outside of my lecture scope.
        
        My lecture notes:
        {lecture_input}
        """

        response = client.models.generate_content(
        model="gemini-3.8-flash", contents = prompt)

        summary = response.text

        if not summary or not summary.strip():
            raise ValueError("Gemini Error: Returned blank")

        summ_txt.config(state = "normal")
        summ_txt.delete("1.0", tk.END)
        summ_txt.insert(tk.END, summary)
        summ_txt.config(state = "disabled")

    except Exception as e: #show encountered error when summarizing
        messagebox.showerror("GEMINI SUMMARY ERROR", f"Could not summarize:\n{e}")

    finally: #re-enable button
        summ_btn.config(state = "normal", text = "SUMMARIZE")

# -Expoert~
def export():
    summary = summ_txt.get("1.0", tk.END).strip()

    if not summary:
        messagebox.showwarning("NO SUMMARY", "Nothing to export!")
        return

    #open the Save As window
    save_path = filedialog.asksaveasfilename(defaultextension = ".txt", filetypes = [("Text Files", "*.txt")], title = "SAVE SUMMARY")

    if save_path:
        try:
            with open(save_path, "w", encoding = "utf-8") as file:
                file.write(summary)

        except Exception as e:
            messagebox.showerror("EXPORT ERROR", str(e))

# ~RESET~
def reset():
    global sel_file

    answer = messagebox.askyesno("CONFIRM RESET", "Are you sure you want to reset everything?")

    if answer:
        sel_file = None #clear selected file path
        filename_l.config(text = "No file selected!") #reset filename label
        summ_txt.config(state="normal")
        summ_txt.delete("1.0", tk.END)
        summ_txt.config(state="disabled")

# ~Exit~
def exit_prog():
    answer = messagebox.askyesno("CONFIRM EXIT", "Are you sure you want to exit?")

    if answer:
        main_window.destroy()

#   -TOP LABEL-
title_l = tk.Label(
    main_window, text = "Welcome to LECTURE SUMMARIZER!", font = ("Times New Roman", 30, "bold"),
    bg = "white", fg = "black")
title_l.grid(row = 0, column = 0, columnspan = 2, pady = (30, 5))


instructions = tk.Label(main_window, text = "Upload your lecture PDF or plain text and GEMINI will give you a bullet-point summary",
                        font = ("Times New Roman", 16, "italic"), bg = "white", fg = "black")
instructions.grid(row = 1, column = 0, columnspan = 2)


#   -UPLOAD-
upload_f = tk.Frame(main_window)
upload_f.grid(row = 2, column = 0, columnspan = 2, pady = 10)


#   -FILE NAME-
filename_l = tk.Label(upload_f, text = "No file selected!", width = 20, font = ("Times New Roman", 16), bg = "white", fg = "#93CAED", bd = 1, relief = "groove", padx = 10, pady = 10)
filename_l.grid(row = 0, column = 0, padx = 10)

#   -UPLOAD-
upload_btn = tk.Button(upload_f, text = "UPLOAD", width = 15, height = 2, font = ("Times New Roman", 16, "bold"), command = upload)
upload_btn.grid(row = 0, column = 1)

#   -SUMMARY AREA-
# ~Generated Summary Display~
gen_summ = tk.Frame(main_window)
gen_summ.grid(row = 3, column = 0, columnspan = 2, padx = 40, pady = 30, sticky = "nsew")

summary_f = tk.Frame(gen_summ)
summary_f.grid(row = 0, column =0, sticky="nsew")

summary_l = tk.Label(summary_f, text="SUMMARY:", font=("Times New Roman", 18, "bold"), bg="white", fg="black", anchor="w")
summary_l.grid(row = 0, column = 0, sticky = "w",pady = (0, 10))

# -TEXTBOX WITH SCROLLBAR-
textbox_f = tk.Frame(summary_f)
textbox_f.grid(row = 1, column = 0, sticky = "nsew")

scrollbar = tk.Scrollbar(textbox_f)
scrollbar.grid(row = 0, column = 1, sticky = "ns")

summ_txt = tk.Text(textbox_f, font = ("Times New Roman", 14), wrap = "word", bd = 1, relief = "solid", yscrollcommand = scrollbar.set, state = "disabled")
summ_txt.grid(row=0, column=0)

scrollbar.config(command = summ_txt.yview)

#   -BUTTONS-
btn_f = tk.Frame(gen_summ)
btn_f.grid(row = 0, column = 1, padx = (20, 0))

# ~Summarize~
summ_btn = tk.Button(btn_f, text = "SUMMARIZE", width = 12, height = 2, font = ("Times New Roman", 14, "bold"), command = summarize)
summ_btn.grid(row = 0, column = 0, pady = (20,10))

# ~Export~
export_btn = tk.Button(btn_f, text = "EXPORT", width = 12, height = 2, font = ("Times New Roman", 14, "bold"), command = export)
export_btn.grid(row = 1, column = 0, pady = 10)

# ~Reset~
reset_btn = tk.Button(btn_f, text = "RESET", width = 12, height = 2, font = ("Times New Roman", 14, "bold"), command = reset)
reset_btn.grid(row = 2, column = 0, pady =10)

# ~QUIT~
quit_btn = tk.Button(main_window, text = "QUIT", width = 12, height = 2, font = ("Times New Roman", 14, "bold"), command = exit_prog)
quit_btn.grid(row = 4, column = 1, padx = 20, pady = 20, sticky = "e")

# -Grid Layout~
summary_f.grid_rowconfigure(1, weight = 1)
summary_f.grid_columnconfigure(0, weight = 1)

textbox_f.grid_rowconfigure(0, weight = 1)
textbox_f.grid_columnconfigure(0, weight = 1)

main_window.grid_columnconfigure(0, weight = 1)
main_window.grid_columnconfigure(1, weight = 1)
main_window.grid_rowconfigure(3, weight = 1)

gen_summ.grid_columnconfigure(0, weight = 1)
gen_summ.grid_rowconfigure(0, weight = 1)

main_window.mainloop()