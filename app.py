from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Lista com a nova chave "link" adicionada
meus_jogos = [
    {
        "titulo": "Elden Ring",
        "plataforma": "PC / Xbox",
        "genero": "Action RPG",
        "nota": "⭐⭐⭐⭐⭐",
        "imagem": "http://einerd.com/wp-content/uploads/2026/06/Elden-Ring.webp",
        "link": "https://www.bandainamcoent.com/games/elden-ring",
        "comentario": "Um dos melhores mundos abertos já criados. Desafiador e recompensador!"
    },
    {
        "titulo": "The Legend of Zelda: Tears of the Kingdom",
        "plataforma": "Nintendo Switch",
        "genero": "Aventura / RPG",
        "nota": "⭐⭐⭐⭐⭐",
        "imagem": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSNYQd1oK0OIiL-PGuvpA679DAN6JAicznkS3ymVsTcb7ulkjctsRjky7c&s=10",
        "link": "https://www.zelda.com/tears-of-the-kingdom/pt/",
        "comentario": "A mecânica de construir coisas dá uma liberdade absurda para o jogador."
    }
]

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        # Captura todos os dados, incluindo o novo link
        novo_jogo = {
            "titulo": request.form.get('titulo'),
            "plataforma": request.form.get('plataforma'),
            "genero": request.form.get('genero'),
            "nota": "⭐" * int(request.form.get('nota')),
            "imagem": request.form.get('imagem') or "https://images.unsplash.com/photo-1538481199705-c710c4e965fc?w=500&q=80",
            "link": request.form.get('link') or "https://www.google.com", # Link padrão se ficar vazio
            "comentario": request.form.get('comentario')
        }
        meus_jogos.append(novo_jogo)
        return redirect(url_for('home'))

    estatisticas = {
        "total_jogos": len(meus_jogos),
        "autor": "Seu Nome Gamer"
    }
    
    return render_template('index.html', jogos=meus_jogos, stats=estatisticas)

if __name__ == '__main__':
    app.run(debug=True)