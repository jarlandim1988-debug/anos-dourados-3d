# Junta as partes em um único index.html, que é o jogo inteiro. Uso: bash src/build.sh [saída]
cd "$(dirname "$0")"
{ cat head.html
echo '<!-- Bonecos feitos no Blender: malhas, pesos, expressões e animações, em base64. As fontes ficam na pasta blender/ do repositório. -->'
echo '<script>'; cat modelos.js; echo '</script>'
cat <<'X'
<script>
{ // Three.js r160 por CDN, com endereços reserva
 const urls=['https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js','https://unpkg.com/three@0.160.0/build/three.min.js','https://cdnjs.cloudflare.com/ajax/libs/three.js/0.160.0/three.min.js'];
 const falha=t=>{document.getElementById('jogar').textContent='Não foi possível abrir';document.getElementById('teclas').textContent=t};
 const tenta=i=>{if(!urls[i])return falha('A biblioteca 3D não carregou. Verifique a internet e recarregue a página.');const s=document.createElement('script');s.src=urls[i];s.onload=()=>{try{iniciarJogo()}catch(e){console.error(e);falha('Este navegador não conseguiu iniciar o 3D (WebGL). Tente outro navegador ou ative a aceleração gráfica.')}};s.onerror=()=>tenta(i+1);document.body.append(s)};
 addEventListener('DOMContentLoaded',()=>tenta(0));
}
function iniciarJogo(){
X
cat missoes.js; sed -e '/^\/\/@@BONECOS/{r bonecos.js
d}' jogo.js
echo '}
</script>
</body>
</html>'
} > "${1:-../index.html}"
