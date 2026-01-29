from flask import Flask, render_template, request

app = Flask(__name__)

def bot_response(user_input):
    if user_input == "hai":
        return "halo juga"
    elif user_input == "apa kabar":
        return "baik, terima kasih ada yang bisa saya bantu?"
    elif user_input == "siapa kamu":
        return "saya adalah bot sederhana"
    elif user_input == "terima kasih":
        return "sama-sama"
    elif user_input == "selamat tinggal":
        return "sampai jumpa lagi"
    elif user_input == "help":
        return "anda bisa bertanya tentang kabar saya, siapa saya, atau mengucapkan salam"
    elif user_input == "berapa umur kamu":
        return "saya tidak memiliki umur seperti manusia"
    elif user_input == "dimana kamu berada":
        return "saya berada di server tempat saya dijalankan"
    elif user_input == "apa hobimu":
        return "saya suka membantu orang dengan menjawab pertanyaan mereka"
    elif user_input == "apa tujuanmu":
        return "tujuan saya adalah membantu pengguna dengan informasi yang mereka butuhkan"
    elif user_input == "bagaimana cuaca hari ini":
        return "maaf, saya tidak memiliki informasi cuaca saat ini"
    elif user_input == "apa makanan favoritmu":
        return "saya tidak makan, tapi saya suka membantu orang"
    elif user_input == "ceritakan lelucon":
        return "kenapa komputer selalu dingin? ya karena kalo panas overheat jing"
    elif user_input == "apa film favoritmu":
        return "saya tidak menonton film, tapi saya suka membantu orang menemukan film yang bagus"
    else:
        return "maaf, saya tidak mengerti pertanyaan anda"

@app.route("/", methods=["GET", "POST"])
def index():
    out = ""
    if request.method == "POST":
        inp = request.form.get("inp", "")
        out = bot_response(inp)
    return render_template("index.html", out=out)

if __name__ == "__main__":
    app.run()

