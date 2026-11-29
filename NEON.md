# Guardar os dados fora do Render (grátis)

O Render grátis apaga os ficheiros quando reinicia. Com uma base de dados Postgres externa os dados ficam guardados para sempre.

## 1. Criar a base de dados (5 min)
1. Vai a https://neon.tech e cria conta (podes entrar com o Google/GitHub). Plano **Free**.
2. Cria um projeto. Nome: `mindsync`. Região: **Europe (Frankfurt)** ou a mais próxima.
3. No ecrã do projeto, carrega em **Connect**. Aparece um link que começa por `postgresql://`. Carrega em **Copy snippet** / copiar.
   (Se houver uma opção "Pooled connection", pode ficar ligada, funciona na mesma.)

## 2. Ligar ao Render
1. render.com > serviço `mindsync-api` > **Environment** > **Add Environment Variable**.
2. Nome: `DATABASE_URL`. Valor: o link que copiaste. Guardar.

## 3. Publicar o código novo
No terminal, dentro da pasta do projeto:
```
git add -A
git commit -m "Base de dados externa"
git push
```
Espera que o Render fique **Live**.

## 4. Confirmar
Abre `https://mindsync-api.onrender.com/dashboard?token=O_TEU_TOKEN`. Deve abrir vazio e ir enchendo com o tracker.
Prova: no Render, **Manual Deploy > Deploy latest commit**. Depois do deploy, os dados continuam lá.

## Notas
- Sem `DATABASE_URL` o servidor usa SQLite local (como antes). Útil para testes no PC.
- O link da base de dados é segredo, como o token. Não o ponhas no GitHub.
- Os dados antigos do Render não passam para o Neon. Se quiseres guardá-los, descarrega o CSV no /explore antes.
