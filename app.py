from flask import Flask, render_template, request, send_file
from PIL import Image, ImageDraw, ImageFont

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    # 1. Prejem slike iz obrazca
    file = request.files["image"]
    top_text = request.form.get("top_text", "")
    bottom_text = request.form.get("bottom_text", "")

    # 2. Shranimo naloženo sliko
    filepath = "uploaded.png"
    file.save(filepath)

    # 3. Odpremo in obdelamo sliko
    img = Image.open(filepath)
    draw = ImageDraw.Draw(img)

    # 4. Font, ki deluje v Dockerju
    

    # 5. Dodajanje besedila
    width, height = img.size
    font_size=int (height/5)
    
    font = ImageFont.truetype("DefLeppardRegular.ttf",font_size)
    draw.text((width/2, 10), top_text, fill="white", anchor="mt", font=font)
    draw.text((width/2, height - 10), bottom_text, fill="white", anchor="mb", font=font)
    
    

    # 6. Shranimo končni meme
    output_path = "meme.png"
    img.save(output_path)

    # 7. Vrni generirano sliko
    return send_file(output_path, mimetype="image/png")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
