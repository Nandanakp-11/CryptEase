from tkinter import *
from tkinter import messagebox
import base64
import os

# Magic string to verify password correctness
VERIFICATION_TOKEN = "<<VALID>>"

def decrypt_logic(text_input, password_input, window):
    password = password_input.get()
    encrypted_text = text_input.get(1.0, END).strip()

    if password == "":
        messagebox.showerror("Error", "Input Password")
        return

    try:
        # Base64 decode first
        decode_message = encrypted_text.encode("utf-8")
        base64_bytes = base64.b64decode(decode_message)
        
        # XOR Decryption logic
        key_bytes = password.encode("utf-8")
        key_len = len(key_bytes)
        decrypted_bytes = bytes(b ^ key_bytes[i % key_len] for i, b in enumerate(base64_bytes))
        
        # Decode to string
        decrypted_string = decrypted_bytes.decode("utf-8")
        
        # Verify Token
        if decrypted_string.startswith(VERIFICATION_TOKEN):
            # Success: Remove token and show result
            original_message = decrypted_string[len(VERIFICATION_TOKEN):]
            
            # Show Result in a new clean window
            result_screen = Toplevel(window)
            result_screen.title("Decryption Successful")
            result_screen.geometry("400x200")
            result_screen.configure(bg="#00bd56")
            
            Label(result_screen, text="DECRYPTED TEXT", font="arial", fg="white", bg="#00bd56").place(x=10, y=0)
            text_result = Text(result_screen, font="roboto 10", bg="white", relief=GROOVE, wrap=WORD, bd=0)
            text_result.place(x=10, y=40, width=380, height=150)
            text_result.insert(END, original_message)
            
        else:
            # Token missing = Wrong Password (or corrupted data)
            raise ValueError("Invalid Password")

    except Exception:
        messagebox.showerror("Decryption Error", "Incorrect Password or Invalid Data")


def open_decrypt_window():
    decrypt_window = Toplevel(screen)
    decrypt_window.title("Decryption")
    decrypt_window.geometry("400x350")
    decrypt_window.configure(bg="#00bd56")

    Label(decrypt_window, text="Enter Encrypted Text:", font=("calibri", 12), bg="#00bd56", fg="white").place(x=10, y=10)
    
    # Input Text Area
    text_decrypt = Text(decrypt_window, font="roboto 10", bg="white", relief=GROOVE, wrap=WORD, bd=0)
    text_decrypt.place(x=10, y=40, width=380, height=120)

    Label(decrypt_window, text="Enter Password:", font=("calibri", 12), bg="#00bd56", fg="white").place(x=10, y=170)
    
    # Password Entry
    code_decrypt = StringVar()
    Entry(decrypt_window, textvariable=code_decrypt, width=25, bd=0, font=("arial", 15), show="*").place(x=10, y=200)

    # Decrypt Action Button
    Button(decrypt_window, text="DECRYPT", height="2", width=23, bg="#1089ff", fg="white", bd=0, 
           command=lambda: decrypt_logic(text_decrypt, code_decrypt, decrypt_window)).place(x=10, y=250)


def encrypt():
    password = code.get()

    if password == "":
        messagebox.showerror("encryption", "Input Password")
    else:
        try:
            message = text1.get(1.0, END).strip()
            
            # Add Verification Token
            message_with_token = VERIFICATION_TOKEN + message
            
            # XOR Encryption logic
            encode_message = message_with_token.encode("utf-8")
            key_bytes = password.encode("utf-8")
            key_len = len(key_bytes)
            xor_bytes = bytes(b ^ key_bytes[i % key_len] for i, b in enumerate(encode_message))
            
            # Base64 encode
            base64_bytes = base64.b64encode(xor_bytes)
            encrypt_text = base64_bytes.decode("utf-8")

            screen1 = Toplevel(screen)
            screen1.title("encryption")
            screen1.geometry("400x200")
            screen1.configure(bg="#ed3833")

            Label(screen1, text="ENCRYPT", font="arial", fg="white", bg="#ed3833").place(x=10, y=0)
            text2 = Text(screen1, font="roboto 10", bg="white", relief=GROOVE, wrap=WORD, bd=0)
            text2.place(x=10, y=40, width=380, height=150)

            text2.insert(END, encrypt_text)
        except Exception as e:
            messagebox.showerror("Encryption Error", str(e))


def main_screen():
    global screen
    global code
    global text1

    screen = Tk()
    screen.geometry("375x398")
    screen.title("CryptEase")

    def reset():
        code.set("")
        text1.delete(1.0, END)

    Label(text="Enter text for encryption", fg="black", font=("calbri", 13)).place(x=10, y=10)
    text1 = Text(font="Robote 20", bg="white", relief=GROOVE, wrap=WORD, bd=0)
    text1.place(x=10, y=50, width=355, height=100)

    Label(text="Enter secret key for encryption", fg="black", font=("calibri", 13)).place(x=10, y=170)

    code = StringVar()
    Entry(textvariable=code, width=19, bd=0, font=("arial", 25), show="*").place(x=10, y=200)

    Button(text="ENCRYPT", height="2", width=23, bg="#ed3833", fg="white", bd=0, command=encrypt).place(x=10, y=250)
    
    # Change: Decrypt button now opens the separate window
    Button(text="DECRYPT WINDOW", height="2", width=23, bg="#00bd56", fg="white", bd=0, command=open_decrypt_window).place(x=200, y=250)
    
    Button(text="RESET", height="2", width=50, bg="#1089ff", fg="white", bd=0, command=reset).place(x=10, y=300)

    screen.mainloop()

if __name__ == "__main__":
    main_screen()


                                                                              




 

