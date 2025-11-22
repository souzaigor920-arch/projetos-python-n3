import PyPDF2

def conversor(pdf_path, txt_path):
    try:
        with open(pdf_path, "rb") as pdf_file:
            reader = PyPDF2.PdfReader(pdf_file)
            texto_total = ""

            print(f"PDF tem {len(reader.pages)} páginas.\n")

            for num , pagina in enumerate(reader.pages):
                try:
                    texto = pagina.extract_text()
                    if texto :
                        texto_total += texto +"\n"
                    else:
                        texto_total += f"[Página {num+1} não possui texto]\n"

                except:
                    texto_total += f"[Erro ao ler a pagina {num+1}]\n"
        with open(txt_path, "w", encoding="utf-8") as txt_file:
            txt_file.write(texto_total)

        print("Arquivo convertido com sucesso! -> {txt_path}")

    except Exception as e:
        print(f"Erro{e}")

print("===Conversor PDF para TXT===")
pdf_path = input("PDF: ")
txt_path = input("Aquivo TXT: ")

conversor(pdf_path, txt_path)
        