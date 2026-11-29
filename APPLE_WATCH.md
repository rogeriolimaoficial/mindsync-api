# Apple Watch: atalho que envia o sono (versão mínima)

Só 5 ações. O servidor faz as contas todas (fases do sono, sobreposições, formatos de data).

**Antes:** Apple Watch a dormir contigo, app Sono ligada. Servidor atualizado (`git push`) e Live no Render.

Atalhos > **+** > nome `MindSync Sono`. Adiciona as ações pela ordem, pesquisando o nome na barra de ações (se o iPhone estiver em português, procura "Saúde", "Repetir", "Texto", "Combinar", "URL").

1. **Find Health Samples**
   - Filtro 1: *Type* é *Sleep*
   - Filtro 2: *Start Date* está nos últimos *1 day*
2. **Repeat with Each** (o item é cada amostra de sono). Dentro do ciclo põe uma ação **Text** com este conteúdo:
   `[Value]|[Start Date]|[End Date]`
   Escreve os `|` à mão. Os três parênteses são variáveis: toca na variável **Repeat Item** (aparece na barra por cima do teclado) e, para cada uma, escolhe a propriedade **Value**, **Start Date**, **End Date**.
3. **Combine Text**, depois do fim do ciclo (*End Repeat*): entrada = *Repeat Results*, separador = **New Lines**.
4. **Get Contents of URL**
   - URL (copiar e colar, trocando o token):
     `https://mindsync-api.onrender.com/api/biometrics/apple-watch-text?user_id=rogerio&token=O_TEU_TOKEN`
   - Toca em *Show More*, método **POST**, corpo do pedido **File**, e escolhe o resultado do *Combine Text*.
5. **Show Result** (só para ver o que o servidor respondeu).

## Testar
Depois de acordares, com o iPhone desbloqueado, toca em ▶. Aceita as permissões de Saúde (Sono). Deve aparecer `"status":"success"` com os minutos por fase. Se aparecer erro, tira screenshot e manda.

## Depois (opcional): HRV e frequência cardíaca em repouso
Faz a mesma coisa que nos passos 1 a 3, mas com *Type* = *Heart Rate Variability*, e o texto dentro do ciclo `HRV|[Value]`. Faz outra com *Resting Heart Rate* e o texto `FC|[Value]`. Antes do passo 4, junta os três textos com um **Combine Text** ou um **Text** que tenha as três variáveis, uma por linha.

## No dia a dia
Os dados de Saúde estão encriptados com o iPhone bloqueado, por isso uma automação a hora fixa pode falhar. Põe o atalho no ecrã inicial (partilhar > Adicionar ao ecrã principal) e toca nele depois de acordares.
