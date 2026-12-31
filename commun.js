/* Dessins et styles partagés par l'écran et les téléphones */
const MONSTRES = ["<path d=\"M18 34 L10 4 L38 20Z M82 34 L90 4 L62 20Z\" fill=\"#fff\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M50 14C88 14 96 50 92 84C90 108 76 112 50 112C24 112 10 108 8 84C4 50 12 14 50 14Z\" fill=\"currentColor\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"34\" cy=\"50\" r=\"13\" fill=\"#fff\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"37\" cy=\"52\" r=\"5.8500000000000005\" fill=\"#16102b\" /><circle cx=\"66\" cy=\"50\" r=\"13\" fill=\"#fff\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"63\" cy=\"52\" r=\"5.8500000000000005\" fill=\"#16102b\" /><path d=\"M28 76Q50 104 72 76Z\" fill=\"#16102b\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M36 78l5 9 6-8M54 79l6 8 5-9\" fill=\"#fff\" />", "<path d=\"M50 8L60 18L74 12L78 27L92 30L88 45L98 56L89 66L95 82L82 87L80 112H20L18 87L5 82L11 66L2 56L12 45L8 30L22 27L26 12L40 18Z\" fill=\"currentColor\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"50\" cy=\"48\" r=\"21\" fill=\"#fff\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"54\" cy=\"52\" r=\"9.450000000000001\" fill=\"#16102b\" /><path d=\"M32 86Q50 78 68 86\" fill=\"none\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M42 83v10h8V82\" fill=\"#fff\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "<path d=\"M35 24Q30 4 18 4M65 24Q70 4 82 4\" fill=\"none\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"17\" cy=\"4\" r=\"7\" fill=\"#ffe03a\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"83\" cy=\"4\" r=\"7\" fill=\"#ffe03a\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M14 112V50C14 12 86 12 86 50V112L74 102L62 112L50 102L38 112L26 102Z\" fill=\"currentColor\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"28\" cy=\"54\" r=\"10\" fill=\"#fff\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"30\" cy=\"54\" r=\"4.5\" fill=\"#16102b\" /><circle cx=\"50\" cy=\"44\" r=\"12\" fill=\"#fff\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"50\" cy=\"47\" r=\"5.4\" fill=\"#16102b\" /><circle cx=\"72\" cy=\"54\" r=\"10\" fill=\"#fff\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"70\" cy=\"54\" r=\"4.5\" fill=\"#16102b\" /><ellipse cx=\"50\" cy=\"80\" rx=\"11\" ry=\"9\" fill=\"#16102b\"/><path d=\"M43 84Q50 76 57 84\" fill=\"#ff4fa3\" />", "<rect x=\"8\" y=\"20\" width=\"84\" height=\"92\" fill=\"currentColor\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\" rx=\"16\"/><path d=\"M50 20V6M40 8L50 20L62 6\" fill=\"none\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M12 46H88L84 66Q68 74 56 62L50 54L44 62Q32 74 16 66Z\" fill=\"#16102b\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M24 52l10 0M62 52l10 0\" fill=\"none\" stroke=\"#fff\" stroke-width=\"5\" stroke-linecap=\"round\"/><path d=\"M34 88Q56 98 70 82\" fill=\"none\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "<path d=\"M30 22L38 2L50 18L62 2L70 22Z\" fill=\"#ff4fa3\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M50 16C78 16 78 40 78 62C96 58 98 74 92 86C88 96 78 90 78 90V112H22V90C22 90 12 96 8 86C2 74 4 58 22 62C22 40 22 16 50 16Z\" fill=\"currentColor\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"39\" cy=\"46\" r=\"10\" fill=\"#fff\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"39\" cy=\"43\" r=\"4.5\" fill=\"#16102b\" /><circle cx=\"62\" cy=\"46\" r=\"14\" fill=\"#fff\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"62\" cy=\"50\" r=\"6.3\" fill=\"#16102b\" /><path d=\"M34 76H66V88Q50 98 34 88Z\" fill=\"#fff\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M45 76V91M56 76V91\" fill=\"none\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "<path d=\"M50 6L62 32L92 30L76 56L92 84L66 86Q80 112 50 112Q20 112 34 86L8 84L24 56L8 30L38 32Z\" fill=\"currentColor\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"40\" cy=\"54\" r=\"11\" fill=\"#fff\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"43\" cy=\"57\" r=\"4.95\" fill=\"#16102b\" /><circle cx=\"62\" cy=\"54\" r=\"11\" fill=\"#fff\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"61\" cy=\"57\" r=\"4.95\" fill=\"#16102b\" /><path d=\"M28 40L46 44M74 40L56 44\" fill=\"none\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M38 82Q50 70 62 82\" fill=\"none\" stroke=\"#16102b\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>"];
const BOUCHE = "<path d=\"M20 90Q70 10 130 44Q190 6 250 84Q236 214 136 220Q40 214 20 90Z\" fill=\"#e3002b\" stroke=\"#101010\" stroke-width=\"7\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M52 96Q132 60 218 92Q196 178 136 182Q74 178 52 96Z\" fill=\"#101010\" stroke=\"#101010\" stroke-width=\"7\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M60 94Q132 62 210 90L200 116Q132 98 70 118Z\" fill=\"#fff\" stroke=\"#101010\" stroke-width=\"7\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M92 162Q136 128 180 160Q160 180 136 181Q110 180 92 162Z\" fill=\"#ff7a9c\" stroke=\"#101010\" stroke-width=\"7\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M60 58Q84 38 104 46\" fill=\"none\" stroke=\"#fff\" stroke-width=\"10\" stroke-linecap=\"round\"/>";
const MEGA = "<path d=\"M10 86L70 70V150L10 134Z\" fill=\"#e3002b\" stroke=\"#101010\" stroke-width=\"7\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M70 70L210 10V210L70 150Z\" fill=\"#fff\" stroke=\"#101010\" stroke-width=\"7\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><ellipse cx=\"210\" cy=\"110\" rx=\"26\" ry=\"100\" fill=\"#101010\" stroke=\"#101010\" stroke-width=\"7\"/><path d=\"M34 142L52 206H86L72 150Z\" fill=\"#00a7e8\" stroke=\"#101010\" stroke-width=\"7\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M100 74L180 40\" fill=\"none\" stroke=\"#cfcfcf\" stroke-width=\"10\" stroke-linecap=\"round\"/>";
const DIABLE = "<path d=\"M-40 -36Q-70 -56 -56 -92Q-44 -62 -20 -56ZM40 -36Q70 -56 56 -92Q44 -62 20 -56Z\" fill=\"#06141c\" /><path d=\"M0 -60C46 -60 56 -24 46 10C38 44 20 58 0 72C-20 58 -38 44 -46 10C-56 -24 -46 -60 0 -60Z\" fill=\"#ff4d8d\" stroke=\"#06141c\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M-34 -16L-8 -4M34 -16L8 -4\" fill=\"none\" stroke=\"#06141c\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"-18\" cy=\"4\" r=\"7\" fill=\"#06141c\" /><circle cx=\"18\" cy=\"4\" r=\"7\" fill=\"#06141c\" /><path d=\"M-22 28Q0 48 24 24Q0 34 -22 28Z\" fill=\"#fff\" stroke=\"#06141c\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M0 72L-8 92L0 100L8 92Z\" fill=\"#06141c\" />";
const ANGE = "<ellipse cx=\"0\" cy=\"-84\" rx=\"36\" ry=\"11\" fill=\"none\" stroke=\"#06141c\" stroke-width=\"16\"/><ellipse cx=\"0\" cy=\"-84\" rx=\"36\" ry=\"11\" fill=\"none\" stroke=\"#ffd21f\" stroke-width=\"7\"/><path d=\"M-44 0Q-100 -50 -96 20Q-90 60 -40 40ZM44 0Q100 -50 96 20Q90 60 40 40Z\" fill=\"#fff\" stroke=\"#06141c\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"0\" cy=\"0\" r=\"52\" fill=\"#7fe3ff\" stroke=\"#06141c\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M-28 -6Q-18 -16 -8 -6M8 -6Q18 -16 28 -6\" fill=\"none\" stroke=\"#06141c\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"0\" cy=\"24\" r=\"8\" fill=\"#06141c\" />";
const OEIL = "<path d=\"M64 0L78 0\" stroke=\"#06141c\" stroke-width=\"6\" stroke-linecap=\"round\"/><path d=\"M61 20L93 30\" stroke=\"#06141c\" stroke-width=\"6\" stroke-linecap=\"round\"/><path d=\"M52 38L63 46\" stroke=\"#06141c\" stroke-width=\"6\" stroke-linecap=\"round\"/><path d=\"M38 52L58 79\" stroke=\"#06141c\" stroke-width=\"6\" stroke-linecap=\"round\"/><path d=\"M20 61L24 75\" stroke=\"#06141c\" stroke-width=\"6\" stroke-linecap=\"round\"/><path d=\"M0 64L0 98\" stroke=\"#06141c\" stroke-width=\"6\" stroke-linecap=\"round\"/><path d=\"M-20 61L-24 75\" stroke=\"#06141c\" stroke-width=\"6\" stroke-linecap=\"round\"/><path d=\"M-38 52L-58 79\" stroke=\"#06141c\" stroke-width=\"6\" stroke-linecap=\"round\"/><path d=\"M-52 38L-63 46\" stroke=\"#06141c\" stroke-width=\"6\" stroke-linecap=\"round\"/><path d=\"M-61 20L-93 30\" stroke=\"#06141c\" stroke-width=\"6\" stroke-linecap=\"round\"/><path d=\"M-64 0L-78 0\" stroke=\"#06141c\" stroke-width=\"6\" stroke-linecap=\"round\"/><path d=\"M-61 -20L-93 -30\" stroke=\"#06141c\" stroke-width=\"6\" stroke-linecap=\"round\"/><path d=\"M-52 -38L-63 -46\" stroke=\"#06141c\" stroke-width=\"6\" stroke-linecap=\"round\"/><path d=\"M-38 -52L-58 -79\" stroke=\"#06141c\" stroke-width=\"6\" stroke-linecap=\"round\"/><path d=\"M-20 -61L-24 -75\" stroke=\"#06141c\" stroke-width=\"6\" stroke-linecap=\"round\"/><path d=\"M-0 -64L-0 -98\" stroke=\"#06141c\" stroke-width=\"6\" stroke-linecap=\"round\"/><path d=\"M20 -61L24 -75\" stroke=\"#06141c\" stroke-width=\"6\" stroke-linecap=\"round\"/><path d=\"M38 -52L58 -79\" stroke=\"#06141c\" stroke-width=\"6\" stroke-linecap=\"round\"/><path d=\"M52 -38L63 -46\" stroke=\"#06141c\" stroke-width=\"6\" stroke-linecap=\"round\"/><path d=\"M61 -20L93 -30\" stroke=\"#06141c\" stroke-width=\"6\" stroke-linecap=\"round\"/><path d=\"M-66 0Q0 -58 66 0Q0 58 -66 0Z\" fill=\"#fff\" stroke=\"#06141c\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"0\" cy=\"0\" r=\"25\" fill=\"#ff4d8d\" stroke=\"#06141c\" stroke-width=\"5\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"0\" cy=\"0\" r=\"11\" fill=\"#06141c\" /><circle cx=\"8\" cy=\"-9\" r=\"5\" fill=\"#fff\" />";
const BOMBE = "<rect x=\"100\" y=\"0\" width=\"10.4\" height=\"10.4\" fill=\"#ffe14a\" /><rect x=\"120\" y=\"0\" width=\"10.4\" height=\"10.4\" fill=\"#ff2f4e\" /><rect x=\"90\" y=\"10\" width=\"10.4\" height=\"10.4\" fill=\"#ff9a1f\" /><rect x=\"110\" y=\"10\" width=\"10.4\" height=\"10.4\" fill=\"#ffe14a\" /><rect x=\"130\" y=\"10\" width=\"10.4\" height=\"10.4\" fill=\"#ff9a1f\" /><rect x=\"80\" y=\"20\" width=\"10.4\" height=\"10.4\" fill=\"#7a3a12\" /><rect x=\"100\" y=\"20\" width=\"10.4\" height=\"10.4\" fill=\"#ff2f4e\" /><rect x=\"120\" y=\"20\" width=\"10.4\" height=\"10.4\" fill=\"#ffe14a\" /><rect x=\"70\" y=\"30\" width=\"10.4\" height=\"10.4\" fill=\"#7a3a12\" /><rect x=\"110\" y=\"30\" width=\"10.4\" height=\"10.4\" fill=\"#ff9a1f\" /><rect x=\"50\" y=\"40\" width=\"30.4\" height=\"10.4\" fill=\"#8f96d8\" /><rect x=\"40\" y=\"50\" width=\"50.4\" height=\"10.4\" fill=\"#8f96d8\" /><rect x=\"30\" y=\"60\" width=\"80.4\" height=\"10.4\" fill=\"#3d2fd0\" /><rect x=\"20\" y=\"70\" width=\"100.4\" height=\"10.4\" fill=\"#3d2fd0\" /><rect x=\"10\" y=\"80\" width=\"20.4\" height=\"10.4\" fill=\"#3d2fd0\" /><rect x=\"30\" y=\"80\" width=\"20.4\" height=\"10.4\" fill=\"#ffffff\" /><rect x=\"50\" y=\"80\" width=\"80.4\" height=\"10.4\" fill=\"#3d2fd0\" /><rect x=\"10\" y=\"90\" width=\"10.4\" height=\"10.4\" fill=\"#3d2fd0\" /><rect x=\"20\" y=\"90\" width=\"20.4\" height=\"10.4\" fill=\"#ffffff\" /><rect x=\"40\" y=\"90\" width=\"90.4\" height=\"10.4\" fill=\"#3d2fd0\" /><rect x=\"10\" y=\"100\" width=\"10.4\" height=\"10.4\" fill=\"#3d2fd0\" /><rect x=\"20\" y=\"100\" width=\"10.4\" height=\"10.4\" fill=\"#ffffff\" /><rect x=\"30\" y=\"100\" width=\"20.4\" height=\"10.4\" fill=\"#3d2fd0\" /><rect x=\"50\" y=\"100\" width=\"10.4\" height=\"10.4\" fill=\"#ff2f4e\" /><rect x=\"60\" y=\"100\" width=\"30.4\" height=\"10.4\" fill=\"#3d2fd0\" /><rect x=\"90\" y=\"100\" width=\"10.4\" height=\"10.4\" fill=\"#ff2f4e\" /><rect x=\"100\" y=\"100\" width=\"30.4\" height=\"10.4\" fill=\"#3d2fd0\" /><rect x=\"10\" y=\"110\" width=\"50.4\" height=\"10.4\" fill=\"#3d2fd0\" /><rect x=\"60\" y=\"110\" width=\"10.4\" height=\"10.4\" fill=\"#ff2f4e\" /><rect x=\"70\" y=\"110\" width=\"10.4\" height=\"10.4\" fill=\"#3d2fd0\" /><rect x=\"80\" y=\"110\" width=\"10.4\" height=\"10.4\" fill=\"#ff2f4e\" /><rect x=\"90\" y=\"110\" width=\"40.4\" height=\"10.4\" fill=\"#3d2fd0\" /><rect x=\"10\" y=\"120\" width=\"120.4\" height=\"10.4\" fill=\"#3d2fd0\" /><rect x=\"10\" y=\"130\" width=\"40.4\" height=\"10.4\" fill=\"#3d2fd0\" /><rect x=\"50\" y=\"130\" width=\"50.4\" height=\"10.4\" fill=\"#ffffff\" /><rect x=\"100\" y=\"130\" width=\"30.4\" height=\"10.4\" fill=\"#3d2fd0\" /><rect x=\"20\" y=\"140\" width=\"100.4\" height=\"10.4\" fill=\"#3d2fd0\" /><rect x=\"30\" y=\"150\" width=\"80.4\" height=\"10.4\" fill=\"#3d2fd0\" />";
const ICB = {"bouchon": "<path d=\"M-14 40V0Q-14 -14 -7 -20V-34H7V-20Q14 -14 14 0V40Z\" fill=\"#0b8f5a\" stroke=\"#0d1b3e\" stroke-width=\"6\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"-14\" y=\"8\" width=\"28\" height=\"18\" fill=\"#fff\" stroke=\"#0d1b3e\" stroke-width=\"6\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M-10 -48Q0 -60 10 -48V-38H-10Z\" fill=\"#e8b36a\" stroke=\"#0d1b3e\" stroke-width=\"6\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M-26 -44L-36 -52M26 -44L36 -52M0 -64V-74\" fill=\"none\" stroke=\"#0d1b3e\" stroke-width=\"6\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "reflexe": "<path d=\"M8 -46L-26 8H-4L-10 46L28 -12H4Z\" fill=\"#ffd21f\" stroke=\"#0d1b3e\" stroke-width=\"6\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "chrono": "<rect x=\"-8\" y=\"-52\" width=\"16\" height=\"14\" fill=\"#fff\" stroke=\"#0d1b3e\" stroke-width=\"6\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"0\" cy=\"6\" r=\"36\" fill=\"#fff\" stroke=\"#0d1b3e\" stroke-width=\"6\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M0 6V-18M0 6L16 14\" fill=\"none\" stroke=\"#0d1b3e\" stroke-width=\"6\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "traitre": "<path d=\"M-46 -18Q-22 -30 0 -14Q22 -30 46 -18Q46 22 18 22Q6 22 0 8Q-6 22 -18 22Q-46 22 -46 -18Z\" fill=\"#8a2be2\" stroke=\"#0d1b3e\" stroke-width=\"6\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><ellipse cx=\"-22\" cy=\"-1\" rx=\"10\" ry=\"7\" fill=\"#fff\"/><ellipse cx=\"22\" cy=\"-1\" rx=\"10\" ry=\"7\" fill=\"#fff\"/><path d=\"M46 -10Q62 0 52 26\" fill=\"none\" stroke=\"#0d1b3e\" stroke-width=\"6\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "prefere": "<path d=\"M0 -44V40M-24 42H24M-40 -30H40\" fill=\"none\" stroke=\"#0d1b3e\" stroke-width=\"6\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M-58 6L-40 -30L-22 6Q-40 22 -58 6Z\" fill=\"#ff5fa2\" stroke=\"#0d1b3e\" stroke-width=\"6\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M22 6L40 -30L58 6Q40 22 22 6Z\" fill=\"#28c7ff\" stroke=\"#0d1b3e\" stroke-width=\"6\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>"};

/* ---------- outils ---------- */
const $ = s => document.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';').replace(/ ([:?!;»])(?!\w)/g, '\u00a0$1').replace(/« /g, '«\u00a0');
const N_ = '#16102b', TR = `stroke="${N_}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"`;

/* ---------- les Blees : un par joueur ---------- */
/* sommeil : paupières [x, y, rayon], puis la narine et le coin de la bouche */
const SOMMEIL = [[[[34, 50, 13], [66, 50, 13]], [50, 66], [63, 88]], [[[50, 48, 21]], [52, 74], [66, 87]], [[[28, 54, 10], [50, 44, 12], [72, 54, 10]], [50, 64], [59, 84]],
  [[], [52, 72], [66, 88]], [[[39, 46, 10], [62, 46, 14]], [50, 64], [63, 90]], [[[40, 54, 11], [62, 54, 11]], [51, 68], [60, 81]]];
function dodo(i) {
  const [yeux, [nx, ny], [bx, by]] = SOMMEIL[i % 6], z = (x, y, t, k) => `<path class="zz" d="M${x} ${y}h${t}l${-t} ${t}h${t}" fill="none" stroke="#16102b" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/><path class="zz" d="M${x} ${y}h${t}l${-t} ${t}h${t}" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>`;
  return yeux.map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="currentColor" stroke="${N_}" stroke-width="5"/><path d="M${x - r} ${y + 1}Q${x} ${y + r * .9} ${x + r} ${y + 1}" fill="none" ${TR}/>`).join('')
    + `<path class="bave" style="transform-origin:${bx}px ${by}px" d="M${bx - 4} ${by}h8v17a6 6 0 1 1-8 0z" fill="#9be8ff" stroke="${N_}" stroke-width="3.5" stroke-linejoin="round"/>`
    + `<g class="morve" style="transform-origin:${nx}px ${ny}px"><circle cx="${nx + 15}" cy="${ny + 4}" r="16" fill="#c9f56b" fill-opacity=".88" stroke="${N_}" stroke-width="3.5"/><path d="M${nx + 8} ${ny - 1}q3-6 9-6" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/></g>`
    + z(84, 2, 13, 0) + z(98, -16, 17, 1) + z(86, -38, 21, 2);
}
/* ---------- accessoires : dessinés autour de (0,0), base du chapeau ou milieu des yeux ---------- */
const CHAPEAUX = [['Rien', ''],
  ['Fête', `<path d="M-20 4L2 -36L22 4Q0 12 -20 4Z" fill="#ff4fa3" ${TR}/><path d="M-11 -10L15 -9M-3 -24L9 -23" stroke="#ffe03a" stroke-width="5"/><circle cx="2" cy="-37" r="7" fill="#ffe03a" ${TR}/>`],
  ['Haut-de-forme', `<path d="M-19 -36H19L16 2H-16Z" fill="#2a2140" ${TR}/><path d="M-17 -12H17V-3H-17Z" fill="#ff2f4e"/><path d="M-32 0H32V8H-32Z" fill="#2a2140" ${TR}/>`],
  ['Casquette', `<path d="M-26 6Q-26 -24 0 -24T26 6Z" fill="#2f8cff" ${TR}/><path d="M12 -2H46Q48 8 38 8H12Z" fill="#ff8a1f" ${TR}/><circle cy="-25" r="4" fill="#ff8a1f" ${TR}/>`],
  ['Père Noël', `<path d="M-24 2Q-14 -36 16 -32Q38 -28 38 -6Q26 -18 24 2Z" fill="#e3002b" ${TR}/><path d="M-28 -2H28V9H-28Z" fill="#fff" ${TR}/><circle cx="38" cy="-4" r="8" fill="#fff" ${TR}/>`],
  ['Cow-boy', `<path d="M-46 -8Q-40 10 0 10T46 -8Q30 2 20 0H-20Q-30 2 -46 -8Z" fill="#c9702b" ${TR}/><path d="M-20 0Q-20 -30 -8 -28Q0 -22 8 -28Q20 -30 20 0Q0 6 -20 0Z" fill="#c9702b" ${TR}/><path d="M-19 -7Q0 0 19 -7" fill="none" stroke="#ffe03a" stroke-width="5"/>`],
  ['Toque', `<path d="M-20 4V-10Q-38 -14 -30 -28Q-22 -38 -12 -30Q0 -44 12 -30Q24 -38 31 -27Q37 -13 20 -10V4Z" fill="#fff" ${TR}/><path d="M-19 -5H19" ${TR}/>`],
  ['Lapin', `<path d="M-6 4Q-34 -12 -24 -36Q-6 -30 -4 2ZM6 4Q34 -12 24 -36Q6 -30 4 2Z" fill="#fff" ${TR}/><path d="M-11 -7Q-22 -18 -20 -27M11 -7Q22 -18 20 -27" fill="none" stroke="#ffb3d6" stroke-width="6" stroke-linecap="round"/>`],
  ['Hélice', `<path d="M-24 6Q-24 -18 0 -18T24 6Z" fill="#ffe03a" ${TR}/><path d="M-8 6Q-8 -14 0 -18Q8 -14 8 6Z" fill="#ff5147"/><path d="M0 -18V-28" ${TR}/><path d="M0 -28Q-28 -40 -28 -28T0 -28Q28 -40 28 -28T0 -28Z" fill="#39c8ff" ${TR}/>`],
  ['Canard', `<g transform="translate(-26 -40) scale(.32)"><path d="M8 62Q34 82 70 66Q88 60 86 40Q88 8 118 8T148 42Q148 58 138 66Q146 142 80 142Q20 142 8 62Z" fill="#ffe03a" stroke="#16102b" stroke-width="15" stroke-linejoin="round"/><path d="M142 34L172 42L144 56Z" fill="#ff8a1f" stroke="#16102b" stroke-width="12" stroke-linejoin="round"/><circle cx="118" cy="34" r="9" fill="#16102b"/></g>`],
];
const VISAGES = [['Rien', ''],
  ['Moustache', `<path d="M0 -4Q-10 -14 -20 -5T-36 -6Q-32 9 -16 7Q-5 6 0 1Q5 6 16 7Q32 9 36 -6Q28 2 20 -5T0 -4Z" fill="#3a1f12" ${TR} style="stroke-width:3"/>`, 1],
  ['Lunettes', `<circle cx="-17" r="14" fill="#fff" fill-opacity=".25" ${TR}/><circle cx="17" r="14" fill="#fff" fill-opacity=".25" ${TR}/><path d="M-3 -2Q0 -6 3 -2" fill="none" ${TR}/>`],
  ['Cœurs', [-18, 18].map(x => `<path transform="translate(${x} 0)" d="M0 14C-22 -2 -14 -17 0 -7C14 -17 22 -2 0 14Z" fill="#ff2f6d" ${TR}/>`).join('') + `<path d="M-5 -4H5" ${TR}/>`],
  ['Monocle', `<circle cx="17" r="15" fill="#d8f6ff" fill-opacity=".35" stroke="#c98a00" stroke-width="6"/><path d="M30 8Q38 24 32 40" fill="none" stroke="#c98a00" stroke-width="4"/>`],
  ['Pirate', `<path d="M-44 -18L44 -6" ${TR}/><path d="M4 -13H32Q34 12 18 14Q4 12 4 -13Z" fill="#16102b" ${TR}/>`],
  ['Clown', `<circle cy="-8" r="11" fill="#ff2f4e" ${TR}/><path d="M-5 -13Q-3 -16 1 -16" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>`, 1],
  ['Joues', `<g fill="#ff7a9c" fill-opacity=".85"><ellipse cx="-29" cy="-3" rx="9" ry="6"/><ellipse cx="29" cy="-3" rx="9" ry="6"/></g>`, 1],
];
/* par silhouette : sommet du crâne [x, y, échelle], milieu des yeux [x, y, échelle], dessous du nez [x, y] */
const PORTE = [[[50, 17, .95], [50, 50, .98], [50, 74]], [[50, 17, .95], [50, 48, 1.1], [50, 79]], [[50, 27, 1], [50, 51, 1.15], [50, 72]], [[50, 22, 1.1], [50, 55, 1.1], [50, 81]], [[50, 20, .9], [51, 47, .82], [50, 72]], [[50, 24, .72], [51, 54, .74], [50, 75]]];
function parure(j, roi) {
  const [c = 0, v = 0] = j.deco || [], [T, Y, N] = PORTE[j.i % 6], C = CHAPEAUX[c], V = VISAGES[v]; let h = '';
  if (V?.[1]) h += `<g transform="translate(${V[2] ? N[0] : Y[0]} ${V[2] ? N[1] : Y[1]}) scale(${Y[2]})">${V[1]}</g>`;
  if (C?.[1] && !roi) h += `<g transform="translate(${T[0]} ${T[1]}) scale(${T[2]})">${C[1]}</g>`;
  return h;
}
function monstre(j, o = {}) {
  const larmes = o.triste ? `<g fill="#7fe3ff" stroke="${N_}" stroke-width="4"><path d="M22 66q-9 14 0 19q9-5 0-19zM80 66q-9 14 0 19q9-5 0-19z"/></g>` : '';
  const cour = o.roi ? `<path d="M24 6L18 -24L36 -10L50 -32L64 -10L82 -24L76 6Z" fill="#ffd21f" ${TR}/>` : '';
  const cage = o.cage ? `<g fill="#d5deea" stroke="${N_}" stroke-width="4">${[0, 1, 2, 3, 4].map(i => `<rect x="${-9 + i * 27}" y="-14" width="8" height="136"/>`).join('')}<rect x="-16" y="-20" width="130" height="12"/><rect x="-16" y="114" width="130" height="12"/></g>` : '';
  return `<svg class="mo"${o.dort ? ' data-dort' : ''} viewBox="${o.cage || o.roi ? '-20 -36 140 166' : j.deco?.[0] ? '-2 -26 104 144' : '-2 -4 104 122'}" style="color:${j.couleur}" aria-hidden="true">${MONSTRES[j.i % 6]}${o.dort ? dodo(j.i) : larmes}${parure(j, o.roi)}${cour}${cage}</svg>`;
}

/* ---------- logo : dessiné au trait, donc le même sans internet ---------- */
const BOITE = `<g stroke="#16102b" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"><path d="M-22 -40Q-30 -66 -40 -70M22 -40Q30 -66 40 -70" fill="none"/><circle cx="-41" cy="-71" r="8" fill="#ff4fa3"/><circle cx="41" cy="-71" r="8" fill="#2ee07a"/><path d="M-46 -34L-62 -12L-46 -8ZM46 -34L62 -12L46 -8Z" fill="#c98a00"/><rect x="-48" y="-38" width="96" height="92" rx="14" fill="#ffe03a"/><path d="M-48 -20V-24Q-48 -38 -34 -38H34Q48 -38 48 -24V-20Z" fill="#ff8a1f"/><circle cx="-19" cy="0" r="20" fill="#fff"/><circle cx="23" cy="2" r="15" fill="#fff"/><path d="M-22 32Q2 50 28 30" fill="none"/><path d="M6 40V49L15 46V36Z" fill="#fff" stroke-width="4"/></g><circle cx="-15" cy="2" r="9" fill="#16102b"/><circle cx="20" cy="4" r="7" fill="#16102b"/><circle cx="-12" cy="-2" r="3" fill="#fff"/><circle cx="22" cy="1" r="2.4" fill="#fff"/>`;
function logo(sous = '', cl = 'logo') {
  const L = [[0, '#ff4fa3', 'M0 0V100M0 0H26A24 24 0 0 1 26 48H0M26 48H31A26 26 0 0 1 31 100H0'], [92, '#ff8a1f', 'M0 0V100'], [130, '#ffe03a', 'E'], [224, '#ffe03a', 'E'],
    [318, '#2ee07a', 'M0 0V100M0 66A34 34 0 1 1 0 68'], [418, '#ff5147', 'O'], [512, '#b48cff', 'M0 34L56 100M56 34L0 100']];
  const E_ = 'M7 76H71A36 36 0 1 0 62 95', O_ = 'M0 66A34 34 0 1 1 0 68';
  const p = d => d === 'E' ? E_ : d === 'O' ? O_ : d;
  const oeil = i => `<path d="M9 68A27 27 0 0 1 61 68Z" transform="translate(0 -1)" fill="#fff"/><g class="iris"><circle cx="${i ? 31 : 40}" cy="56" r="10" fill="${N_}"/><circle cx="${i ? 34 : 43}" cy="52" r="3.4" fill="#fff"/></g>`;
  const t = (c, w, f) => `<g fill="none" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round">${L.map(([x, k, d]) => `<path transform="translate(${x} 0)" d="${p(d)}" stroke="${c || k}"/>`).join('')}</g>`;
  return `<svg class="${cl}" viewBox="-34 -34 636 ${sous ? 222 : 176}" role="img" aria-label="Bleebox ${esc(sous)}"><circle cx="352" cy="67" r="30" fill="${N_}"/>${t(N_, 48)}<g transform="translate(0 8)">${t(N_, 48)}</g>${t('', 22)}
    ${[130, 224].map((x, i) => `<g transform="translate(${x} 0)">${oeil(i)}</g>`).join('')}<circle cx="452" cy="67" r="23" fill="#5a0f1c"/><path d="M432 78Q452 62 472 78Q464 90 452 90T432 78Z" fill="#ff8fc0"/><path d="M442 45H462V54H442Z" fill="#fff"/>
    ${sous ? `<g transform="translate(430 160) rotate(-4)"><rect x="${-24 - sous.length * 11}" y="-27" width="${48 + sous.length * 22}" height="50" rx="12" fill="#fff" stroke="${N_}" stroke-width="8"/><text y="12" text-anchor="middle" font-family="'Lilita One',system-ui,sans-serif" font-size="36" fill="${N_}" textLength="${sous.length * 21}" lengthAdjust="spacingAndGlyphs">${esc(sous)}</text></g>` : ''}</svg>`;
}

/* ---------- icônes, 120 x 120 centrées sur 0,0 ---------- */
const IC = {
  boite_logo: BOITE,
  ...ICB,
  diable: `<g transform="scale(.62) translate(0 -4)">${DIABLE}</g>`,
  ange: `<g transform="scale(.62) translate(0 16)">${ANGE}</g>`,
  bouche: `<g transform="translate(-54 -46) scale(.4)">${BOUCHE}</g>`,
  mega: `<g transform="translate(-50 -46) scale(.42)">${MEGA}</g>`,
  patate: `<g transform="translate(-52 -56) scale(.7)" shape-rendering="crispEdges">${BOMBE}</g>`,
  boule: `<path d="M-32 50L-22 28H22L32 50Z" fill="#c9702b" ${TR}/><circle cy="-6" r="42" fill="#a97bff" ${TR}/><g transform="translate(0 -6) scale(.36)">${OEIL}</g>`,
  nez: `<circle cx="-14" r="38" fill="#ffd9b8" ${TR}/><path d="M-4 -8H56Q62 2 54 10H-4Z" fill="#ffb07a" ${TR}/><circle cx="-14" cy="-12" r="5" fill="${N_}"/><path d="M-30 20Q-16 30 0 22" fill="none" ${TR}/><path d="M-46 -20Q-40 -54 -6 -44Q24 -50 22 -18Q-10 -30 -46 -20Z" fill="#ff5147" ${TR}/>`,
  doigt: `<path d="M-54 -20H-30V34H-54Z" fill="#2456d6" ${TR}/><path d="M-30 -14L-6 -24H48Q58 -24 58 -14T48 -4H18Q28 0 24 8Q26 16 18 20Q18 30 8 32H-14L-30 28Z" fill="#ffd9b8" ${TR}/>`,
  crayon: `<g transform="rotate(45)"><path d="M-13 -54H13V24H-13Z" fill="#ffd21f" ${TR}/><path d="M-13 24H13L0 54Z" fill="#ffd9b8" ${TR}/><path d="M-13 -54H13V-38H-13Z" fill="#ff5fa2" ${TR}/><path d="M-5 43L0 54L5 43Z" fill="${N_}"/></g>`,
  loupe: `<path d="M20 20L48 50" ${TR} style="stroke-width:18"/><circle cx="-8" cy="-10" r="38" fill="#d8f6ff" ${TR}/><g transform="translate(-8 -10) scale(.32)">${OEIL}</g>`,
  marteau: `<g transform="rotate(-35)"><path d="M-6 0H6V56H-6Z" fill="#c9702b" ${TR}/><path d="M-36 -34H36V2H-36Z" fill="#a34a1c" ${TR}/><path d="M-24 -34V2M24 -34V2" ${TR} style="stroke:#ffd21f"/></g><path d="M-52 48H-6V58H-52Z" fill="#a34a1c" ${TR}/>`,
  boite: `<path d="M-14 -6Q10 30 34 8" fill="none" ${TR}/><path d="M-56 -30H-18L-14 14H-52Z" fill="#8fd3ff" ${TR}/><path d="M18 -10H56L52 34H14Z" fill="#ff8fc0" ${TR}/><path d="M-54 -14H-17M16 6H55" ${TR}/>`,
  drapeau: `<path d="M-32 -54V56" ${TR} style="stroke-width:10"/><path d="M-28 -50Q0 -66 22 -48T56 -48V8Q30 20 12 6T-28 8Z" fill="#ff2f4e" ${TR}/>`,
  lettre: `<path d="M-52 -34H52V38H-52Z" fill="#fff" ${TR}/><path d="M-52 -34L0 8L52 -34" fill="none" ${TR}/><path d="M0 34C-26 16 -18 0 -8 0Q-2 0 0 8Q2 0 8 0C18 0 26 16 0 34Z" fill="#ff4d8d" ${TR}/>`,
  jetons: [[-20, 30, '#ff3b30'], [-20, 12, '#fff'], [-20, -6, '#2f8cff'], [26, 34, '#ffd21f'], [26, 16, '#ff3b30']].map(([x, y, c]) => `<path d="M${x - 30} ${y}V${y + 10}A30 13 0 0 0 ${x + 30} ${y + 10}V${y}Z" fill="${c}" ${TR}/><ellipse cx="${x}" cy="${y}" rx="30" ry="13" fill="${c}" ${TR}/>`).join(''),
  bosnie: `<path d="M0 56Q-42 6 -42 -16A42 42 0 0 1 42 -16Q42 6 0 56Z" fill="#1f3fae" ${TR}/><path d="M-16 -40H28V6Z" fill="#ffd21f"/><path d="M-22 -34l4 7 8 1-6 5 2 8-8-4-7 4 2-8-6-5 8-1z" fill="#fff"/>`,
  sniper: `<circle r="38" fill="#fff" ${TR}/><circle r="20" fill="#ff2f4e" ${TR}/><path d="M0 -56V-26M0 26V56M-56 0H-26M26 0H56" ${TR}/>`,
  gilet: `<path d="M-38 -44H-16Q0 -22 16 -44H38V-14Q30 0 40 14V48H-40V14Q-30 0 -38 -14Z" fill="#4d7d57" ${TR}/><path d="M-26 12H-6V32H-26ZM6 12H26V32H6Z" fill="#8fc79a" ${TR}/>`,
  course: `<path d="M-40 -54V56" ${TR} style="stroke-width:10"/><path d="M-36 -48H52V12H-36Z" fill="#fff" ${TR}/>${[0, 1, 2, 3, 4, 5, 6, 7].filter(k => (k + (k >> 2)) % 2 == 0).map(k => `<rect x="${-36 + (k % 4) * 22}" y="${-48 + (k >> 2) * 30}" width="22" height="30" fill="${N_}"/>`).join('')}`,
  bouton: `<path d="M-50 22H50V46H-50Z" fill="#c7d3e6" ${TR}/><path d="M-36 22V6Q-36 -34 0 -34T36 6V22Z" fill="#ff2f4e" ${TR}/><path d="M-20 -4Q-16 -18 -4 -20" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>`,
};
const TEL = c => `<rect x="-36" y="-60" width="72" height="116" rx="12" fill="${c}" ${TR}/>`, MAIN = `<path transform="translate(8 14) rotate(-14)" d="M-9 0Q-9 -11 0 -11T9 0V18L27 23Q34 27 30 48H-6L-22 26Q-22 15 -9 21Z" fill="#ffd9b8" ${TR}/>`;
const MOT = (t, y, c = N_, f = 24) => `<text y="${y}" text-anchor="middle" font-family="system-ui,sans-serif" font-weight="900" font-size="${f}" fill="${c}">${t}</text>`;
const PETIT = (k, c, x, y, s) => `<g transform="translate(${x} ${y}) scale(${s})" style="color:${c}">${MONSTRES[k]}</g>`;
const ECLAT = (() => { let d = ''; for (let i = 0; i < 22; i++) { const r = i % 2 ? 34 : i % 4 ? 60 : 50, a = i * Math.PI / 11; d += `${i ? 'L' : 'M'}${(r * Math.cos(a)).toFixed(0)} ${(r * Math.sin(a)).toFixed(0)}` } return d + 'Z' })();
Object.assign(IC, {
  tape: `${TEL('#7fe3ff')}<path d="M-16 -8L-26 -18M0 -14V-30M18 -8L28 -18" ${TR}/>${MAIN}`,
  stop: `${TEL('#ff2f4e')}${MOT('STOP', -26, '#fff', 23)}${MAIN}`,
  maintenant: `${TEL('#1fae57')}${MOT('MAIN', -34, '#fff', 19)}${MOT('TENANT', -16, '#fff', 15)}${MAIN}`,
  piege: `${TEL('#ffe03a')}<path d="M-20 -24L20 20M20 -24L-20 20" fill="none" stroke="#e3002b" stroke-width="14" stroke-linecap="round"/>`,
  gd: `<rect x="-60" y="-34" width="54" height="72" rx="10" fill="#1fae57" ${TR}/><rect x="6" y="-34" width="54" height="72" rx="10" fill="#ffe03a" ${TR}/><g transform="translate(-33 0)">${MOT('G', 16, '#fff', 42)}</g><g transform="translate(33 0)">${MOT('D', 16, N_, 42)}</g>`,
  choix: `<rect x="-60" y="-44" width="120" height="38" rx="10" fill="#1fae57" ${TR}/><rect x="-60" y="6" width="120" height="38" rx="10" fill="#ff2f4e" ${TR}/>${MOT('BOSNIE', -17, '#fff')}${MOT('PAS BOSNIE', 32, '#fff', 17)}`,
  points: `<circle r="46" fill="#ffd21f" ${TR}/><circle r="34" fill="none" stroke="#c98a00" stroke-width="5"/>${MOT('+', 20, N_, 60)}`,
  boum: `<path d="${ECLAT}" fill="#ff8a1f" ${TR}/>${MOT('BOUM', 8, N_, 23)}`,
  pouce: `<path d="M-54 -8H-30V44H-54Z" fill="#2456d6" ${TR}/><path d="M-30 -4L-10 -24V-50Q-2 -60 8 -50V-18H38Q50 -16 46 -4L38 34Q34 44 24 44H-30Z" fill="#ffd9b8" ${TR}/>`,
  pasbon: `<g transform="rotate(180)"><path d="M54 -8H30V44H54Z" fill="#ff2f4e" ${TR}/><path d="M30 -4L10 -24V-50Q2 -60 -8 -50V-18H-38Q-50 -16 -46 -4L-38 34Q-34 44 -24 44H30Z" fill="#ffd9b8" ${TR}/></g>`,
  tv: `<path d="M-18 -66L0 -46L18 -66" fill="none" ${TR}/><rect x="-60" y="-46" width="120" height="84" rx="14" fill="#ff8a1f" ${TR}/><rect x="-48" y="-35" width="96" height="62" rx="8" fill="#d8f6ff" ${TR}/><circle cx="-18" cy="-6" r="13" fill="#fff" ${TR}/><circle cx="18" cy="-6" r="13" fill="#fff" ${TR}/><circle cx="-18" cy="-1" r="5" fill="${N_}"/><circle cx="18" cy="-1" r="5" fill="${N_}"/><path d="M-30 38L-38 54M30 38L38 54" ${TR}/>`,
  tel: `<g transform="rotate(8)"><rect x="-32" y="-62" width="64" height="120" rx="13" fill="${N_}" stroke="#fff" stroke-width="6"/><rect x="-23" y="-49" width="46" height="84" rx="4" fill="#ffd84a"/><circle cy="46" r="5" fill="#fff"/></g>`,
  groupe: PETIT(1, '#ff8a1f', -64, -30, .6) + PETIT(4, '#2ee07a', 4, -30, .6) + PETIT(0, '#ff4fa3', -36, -22, .72),
  cage: `<g transform="translate(-42 -48) scale(.84)">${monstre({i: 2, couleur: '#9b70ff'}, {cage: true}).replace(/^<svg[^>]*>|<\/svg>$/g, '').replace(/currentColor/g, '#9b70ff')}</g>`,
  cartes: [[-26, -12, '#c6ff3d'], [26, 12, '#5b2bd6'], [0, 0, '#c6ff3d']].map(([x, r, c]) => `<g transform="translate(${x} 0) rotate(${r})"><rect x="-28" y="-46" width="56" height="92" rx="8" fill="${c}" ${TR}/>${c === '#c6ff3d' ? `<g transform="scale(.38)">${DIABLE}</g>` : ''}</g>`).join(''),
  tickets: [[-22, '#ff8a1f', 0], [4, '#ff8a1f', 0], [36, '#9b70ff', 1]].map(([y, c]) => `<path transform="translate(0 ${y - 8}) rotate(-6)" d="M-50 -12H50V-5A6 6 0 0 0 50 7V14H-50V7A6 6 0 0 0 -50 -5Z" fill="${c}" ${TR}/>`).join(''),
  roue: `<circle r="54" fill="#b3121f" ${TR}/>${['#ff3b30', '#ffd21f', '#22c3a6', '#ff8fc0', '#fff', '#3f8cff'].map((c, i) => { const p = a => `${(44 * Math.cos(a)).toFixed(1)} ${(44 * Math.sin(a)).toFixed(1)}`; return `<path d="M0 0L${p(i * Math.PI / 3)}A44 44 0 0 1 ${p((i + 1) * Math.PI / 3)}Z" fill="${c}" stroke="${N_}" stroke-width="4"/>` }).join('')}<path d="M0 -40L-13 -68H13Z" fill="#fff" ${TR}/>`,
});
const icone = (k, cl = 'ic') => IC[k] ? `<svg class="${cl}" viewBox="-66 -78 132 144" aria-hidden="true">${IC[k]}</svg>` : '';

/* ---------- styles ---------- */
const POLICES = {
  monstre: "'Lilita One'", comics: "'Bangers'", arcade: "'Press Start 2P'", foraine: "'Rye'", bistrot: "'Lobster'", tarot: "'Grenze Gotisch'",
  cahier: "'Patrick Hand'", polar: "'Special Elite'", casino: "'Limelight'", love: "'Pacifico'", voyage: "'Lilita One'",
};
/* fond, texte, panneau, texte du panneau, bord, bouton, texte du bouton */
const STYLES = {
  monstre: ['#13b7f0', '#fff', '#fff', '#16102b', '#16102b', '#ffe03a', '#16102b'],
  comics: ['#ff3d9a', '#101010', '#ffe500', '#101010', '#101010', '#fff', '#101010'],
  arcade: ['#2a1160', '#fff', '#0b0620', '#fff', '#39e6ff', '#ffe14a', '#0b0620'],
  foraine: ['#13bdb5', '#0d1b3e', '#b3121f', '#fff', '#0d1b3e', '#ffd21f', '#0d1b3e'],
  bistrot: ['#f26a1b', '#3a1608', '#0a7540', '#fff', '#3a1608', '#fffdf2', '#3a1608'],
  tarot: ['#07302f', '#c6ff3d', '#07302f', '#c6ff3d', '#c6ff3d', '#c6ff3d', '#06141c'],
  cahier: ['#fdfdf8', '#1c2f8f', '#fdfdf8', '#1c2f8f', '#1c2f8f', '#fff36b', '#1c2f8f'],
  polar: ['#1d2126', '#ffd800', '#ffd800', '#121212', '#121212', '#f4f1e6', '#121212'],
  casino: ['#0b6b3a', '#fff', '#7a0c1e', '#ffe9a8', '#ffcf4a', '#fff', '#121212'],
  love: ['#ff86b8', '#6b0732', '#fff', '#c40d56', '#6b0732', '#fff', '#6b0732'],
  voyage: ['#8fdcff', '#0c2a5b', '#1f3fae', '#fff', '#0c2a5b', '#ffd21f', '#0c2a5b'],
};
function hasard(g) { return () => (g = (g * 16807) % 2147483647) / 2147483647 }
function rayons(x, y, R, n, c) {
  let d = ''; const p = a => `${(x + R * Math.cos(a)).toFixed(0)} ${(y + R * Math.sin(a)).toFixed(0)}`;
  for (let i = 0; i < n; i++) d += `M${x} ${y}L${p(2 * Math.PI * i / n)}L${p(2 * Math.PI * (i + .5) / n)}Z`;
  return `<path d="${d}" fill="${c}"/>`;
}
const DECO = {
  monstre(W, H, r) {
    let s = '';
    for (let i = 0; i < W * H / 21000; i++) s += `<g transform="translate(${r() * W | 0} ${r() * H * .7 | 0}) rotate(${r() * 180 | 0})">${['<rect width="22" height="9" rx="4" fill="#fff"/>', '<circle r="8" fill="#ffe03a"/>', '<path d="M0 0Q8 -14 16 0T32 0" fill="none" stroke="#ff4fa3" stroke-width="7" stroke-linecap="round"/>', '<path d="M0 -12L11 8H-11Z" fill="#0a6fd1"/>'][r() * 4 | 0]}</g>`;
    return s + `<path d="M0 ${H - 170}Q${W * .15} ${H - 230} ${W * .3} ${H - 180}T${W * .6} ${H - 190}T${W} ${H - 200}V${H}H0Z" fill="#0a6fd1"/><path d="M0 ${H - 100}Q${W * .2} ${H - 150} ${W * .4} ${H - 110}T${W} ${H - 120}V${H}H0Z" fill="#12308f"/>`;
  },
  comics(W, H) {
    const a = W * .6, b = W * .4;
    return `<defs><pattern id="t1" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="6" cy="6" r="4.5" fill="#d8006f"/><circle cx="17" cy="17" r="4.5" fill="#d8006f"/></pattern><pattern id="t2" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="6" cy="6" r="4" fill="#fff"/><circle cx="17" cy="17" r="4" fill="#fff"/></pattern></defs>
      <path d="M0 ${H * .45}H${W}V${H}H0Z" fill="url(#t1)"/><path d="M${a} 0H${W}V${H}H${b}Z" fill="#00b8f5"/><path d="M${a} 0H${W}V${H * .6}H${a - (a - b) * .6}Z" fill="url(#t2)"/><path d="M${a} -10L${b} ${H + 10}" stroke="#101010" stroke-width="18"/>`;
  },
  arcade(W, H, r) {
    let s = ['#1a0b4a', '#260d5c', '#3a1070', '#541480', '#74188a', '#981f8e', '#bd2a88', '#dd3b7c', '#f3566b', '#ff7a58'].map((c, i) => `<rect y="${i * H * .07}" width="${W}" height="${H * .07 + 1}" fill="${c}"/>`).join('');
    for (let i = 0; i < 40; i++) s += `<rect x="${(r() * W / 8 | 0) * 8}" y="${(r() * H * .35 / 8 | 0) * 8}" width="8" height="8" fill="${['#fff', '#ffe14a', '#39e6ff'][r() * 3 | 0]}"/>`;
    const sol = H - 120;
    for (let x = 0; x < W;) {
      const w = 64 + (r() * 3 | 0) * 16, h = 90 + (r() * 9 | 0) * 16; s += `<rect x="${x}" y="${sol - h}" width="${w + 1}" height="${h}" fill="#2a1160"/>`;
      for (let a = 16; a < w - 12; a += 24) for (let b = 16; b < h - 8; b += 24) if (r() < .5) s += `<rect x="${x + a}" y="${sol - h + b}" width="8" height="8" fill="#ffe14a"/>`;
      x += w;
    }
    return `<g shape-rendering="crispEdges">${s}<rect y="${sol}" width="${W}" height="120" fill="#196a41"/><rect y="${sol}" width="${W}" height="16" fill="#7dff9b"/></g>`;
  },
  foraine(W, H) {
    const n = W > 600 ? 16 : 6, u = W / n; let s = rayons(W / 2, H * .55, W + H, 20, '#0fa3a3');
    for (let i = 0; i < n; i++) s += `<path d="M${i * u} 0H${(i + 1) * u}V22A${u / 2} 26 0 0 1 ${i * u} 22Z" fill="${i % 2 ? '#fff' : '#ff3b30'}" stroke="#0d1b3e" stroke-width="5"/>`;
    s += `<path d="M0 ${H - 70}H${W}V${H}H0Z" fill="#b3121f" stroke="#0d1b3e" stroke-width="6"/>`;
    for (let x = 20; x < W; x += 40) s += `<circle cx="${x}" cy="${H - 52}" r="7" fill="#fff6b0" stroke="#0d1b3e" stroke-width="3"/>`;
    return s;
  },
  bistrot: (W, H) => `<defs><pattern id="pp" width="128" height="192" patternUnits="userSpaceOnUse">${[[64, 48], [0, 144], [128, 144]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="50" ry="58" fill="#ffb11a"/><ellipse cx="${x}" cy="${y + 8}" rx="34" ry="42" fill="#8f2d12"/><ellipse cx="${x}" cy="${y + 16}" rx="17" ry="23" fill="#ff8a1f"/>`).join('')}</pattern></defs><rect width="${W}" height="${H}" fill="url(#pp)"/><path d="M0 ${H - 130}H${W}V${H}H0Z" fill="#8f2d12" stroke="#3a1608" stroke-width="6"/><path d="M0 ${H - 150}H${W}V${H - 116}H0Z" fill="#cfd8dc" stroke="#3a1608" stroke-width="6"/>`,
  tarot(W, H, r) {
    let s = rayons(W / 2, H * 1.4, W + H, 32, '#0c4a45');
    for (let i = 0; i < 34; i++) s += `<path transform="translate(${r() * W | 0} ${r() * H | 0}) scale(${(.4 + r() * .7).toFixed(2)})" d="M0 -16Q2 -2 16 0Q2 2 0 16Q-2 2 -16 0Q-2 -2 0 -16Z" fill="#c6ff3d"/>`;
    return s;
  },
  cahier(W, H) {
    let d = '', m = ''; for (let y = 60; y < H; y += 34) d += `M0 ${y}H${W}`; for (let x = 100; x < W; x += 34) m += `M${x} 0V${H}`;
    const g = W > 600 ? `<g fill="none" stroke="#1c2f8f" stroke-width="4" stroke-linecap="round"><path d="M1150 90q20-34 44 0q26-30 40 4q-4 34-42 60q-36-28-42-64zM130 560l14 30 32 3-24 21 8 32-30-17-28 17 7-32-24-21 32-3zM1130 560q40-40 70 0t60 0M1140 590q40-40 70 0t60 0"/></g>` : '';
    return `<path d="${m}" stroke="#d6e6ff" stroke-width="2"/><path d="${d}" stroke="#9cc2ff" stroke-width="2"/><path d="M${W > 600 ? 76 : 26} 0V${H}" stroke="#ff5a7a" stroke-width="4"/>${g}`;
  },
  polar(W, H) {
    const ruban = (y, a) => { let t = ''; for (let x = -200; x < W + 300; x += 60) t += `M${x} ${y - 22}h30l-24 44h-30z`; return `<g transform="rotate(${a} ${W / 2} ${y})"><path d="M-300 ${y - 22}H${W + 300}V${y + 22}H-300Z" fill="#ffd800"/><path d="${t}" fill="#121212"/></g>` };
    let s = ''; for (let i = 0; i < 9; i++) s += `<path d="M${W * .1} ${60 + i * 54}L${W * .9} ${20 + i * 54}V${46 + i * 54}L${W * .1} ${86 + i * 54}Z" fill="#2c333b"/>`;
    return s + ruban(H - 150, -3) + ruban(18, 1.5);
  },
  casino(W, H) {
    const p = ['M0 -18C22 -2 22 14 8 12L12 22H-12L-8 12C-22 14 -22 -2 0 -18Z', 'M0 20C-28 2 -20 -16 -8 -16Q-2 -16 0 -8Q2 -16 8 -16C20 -16 28 2 0 20Z', 'M0 -20L16 0L0 20L-16 0Z']; let s = '';
    for (let j = 0, y = 40; y < H; y += 80, j++) for (let i = 0, x = j % 2 * 50 + 20; x < W; x += 100, i++) s += `<path transform="translate(${x} ${y})" d="${p[(i + j) % 3]}" fill="#0e7d45"/>`;
    return s + `<ellipse cx="${W / 2}" cy="${H * 1.12}" rx="${W * .75}" ry="${H * .38}" fill="#0a5930" stroke="#ffcf4a" stroke-width="6"/>`;
  },
  love(W, H, r) {
    let s = ''; for (let i = 0; i < W * H / 26000; i++) s += `<path transform="translate(${r() * W | 0} ${r() * H | 0}) rotate(${r() * 50 - 25 | 0}) scale(${(.8 + r() * 2.4).toFixed(1)})" d="M0 20C-28 2 -20 -16 -8 -16Q-2 -16 0 -8Q2 -16 8 -16C20 -16 28 2 0 20Z" fill="${['#ff6ba7', '#ffa9cd', '#ff4d92'][r() * 3 | 0]}"/>`;
    return s;
  },
  voyage(W, H) { // montagnes et vieux pont de Mostar
    const y = H - 120, c = W / 2, e = Math.min(1, W / 700);
    return `<circle cx="${W * .84}" cy="${H * .2}" r="56" fill="#ffe03a" stroke="#0c2a5b" stroke-width="6"/><path d="M-20 ${y}L${W * .16} ${H * .4}L${W * .3} ${H * .62}L${W * .46} ${H * .34}L${W * .66} ${H * .64}L${W * .82} ${H * .44}L${W + 20} ${H * .7}V${H}H-20Z" fill="#3f9d6b" stroke="#0c2a5b" stroke-width="6"/>
      <path d="M0 ${y}H${W}V${H}H0Z" fill="#17a5b8"/><path d="M0 ${y + 34}H${W * .3}M${W * .5} ${y + 60}H${W * .9}" stroke="#7fe3ff" stroke-width="8" stroke-linecap="round"/>
      <g transform="translate(${c} ${y + 10}) scale(${e})"><path d="M-330 20V-70L0 -150L330 -70V20H190Q170 -100 0 -106Q-170 -100 -190 20Z" fill="#f2dfb8" stroke="#0c2a5b" stroke-width="6"/><path d="M-330 20V-160H-236V-92M330 20V-160H236V-92" fill="#e2c68f" stroke="#0c2a5b" stroke-width="6"/></g>`;
  },
};
let styleActuel = null;
/* ombre noire derrière les textes clairs seulement : sur du texte foncé, elle ferait sale */
const OMBRE = '0 .07em .1em #000c, 0 0 .3em #0009';
function ombre(racine) {
  for (const x of racine.querySelectorAll('*')) {
    if (x.closest('svg') || ![...x.childNodes].some(n => n.nodeType === 3 && n.data.trim())) continue;
    const [r, v, b] = getComputedStyle(x).color.match(/[\d.]+/g).map(Number);
    x.style.textShadow = r * .3 + v * .59 + b * .11 > 150 ? OMBRE : 'none';
  }
}
function habille(s, W, H) {
  if (s === styleActuel || !STYLES[s]) return; styleActuel = s;
  const [f, t, p, pt, b, bo, bt] = STYLES[s], st = document.body.style;
  Object.entries({fond: f, txt: t, pan: p, pantxt: pt, bord: b, btn: bo, btntxt: bt, police: POLICES[s] + ", system-ui, sans-serif"}).forEach(([k, v]) => st.setProperty('--' + k, v));
  document.body.dataset.s = s;
  $('#deco').innerHTML = `<svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMax slice" aria-hidden="true">${DECO[s](W, H, hasard(7))}</svg>`;
}
const ICJEU = {bluff: 'nez', qui: 'doigt', dessin: 'crayon', jamais: 'diable', punch: 'bouche', imposteur: 'loupe', encheres: 'jetons', redflag: 'drapeau', tribunal: 'marteau', confession: 'lettre', telephone: 'boite'};
