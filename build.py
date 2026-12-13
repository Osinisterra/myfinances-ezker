#!/usr/bin/env python3
"""Genera las páginas públicas de MyFinances (privacidad y soporte) en español, inglés y portugués.
Uso: python3 build.py  → escribe los .html junto a este archivo (GitHub Pages los sirve tal cual)."""
import re
from pathlib import Path

ROOT = Path(__file__).parent
REPO = "https://github.com/Osinisterra/myfinances-site"
EMAIL = "myfinancesapp.co@gmail.com"
CONTACT = "mailto:" + EMAIL + "?subject=MyFinances"
UPDATED = {"es": "13 de diciembre de 2026", "en": "December 13, 2026", "pt": "13 de dezembro de 2026"}

# Rutas de cada página por idioma (relativas a la raíz del sitio).
PATHS = {
    "privacy": {"es": "privacidad/", "en": "en/privacy/", "pt": "pt/privacidade/"},
    "support": {"es": "soporte/", "en": "en/support/", "pt": "pt/suporte/"},
    "home": {"es": "", "en": "en/", "pt": "pt/"},
}
LANG_NAMES = {"es": "Español", "en": "English", "pt": "Português"}

UI = {
    "es": {"privacy": "Privacidad", "support": "Soporte", "updated": "Última actualización",
           "tagline": "Tus cuentas, tarjetas e inversiones en un solo lugar, al día con tus correos y extractos."},
    "en": {"privacy": "Privacy", "support": "Support", "updated": "Last updated",
           "tagline": "Your accounts, cards and investments in one place, kept up to date with your emails and statements."},
    "pt": {"privacy": "Privacidade", "support": "Suporte", "updated": "Última atualização",
           "tagline": "Suas contas, cartões e investimentos em um só lugar, atualizados com seus e-mails e extratos."},
}

PRIVACY = {
"es": f"""
<h1>Política de privacidad</h1>
<p class="lead">Resumen: <strong>MyFinances no recopila tus datos financieros.</strong> No hay servidores propios con tu información, cuentas de usuario, publicidad, analítica ni rastreo. El desarrollador no puede ver tus cuentas ni tus movimientos. Lo único que puede llegarle es el texto sin datos personales que tú decidas enviar con «Compartir formato» (ver abajo).</p>

<h2>Dónde se guardan tus datos (iPhone)</h2>
<p>Tus cuentas, movimientos, extractos, inversiones y presupuestos se guardan en tu iPhone, protegidos por el cifrado del dispositivo. Si tienes iCloud activo, la app guarda <strong>todo</strong> automáticamente en <strong>tu propio iCloud</strong> (base de datos privada de CloudKit), que solo tú puedes leer, y lo sincroniza con tus otros dispositivos con la misma cuenta de Apple, también lo que llega del correo. Las claves de los extractos y las sesiones del correo se guardan en el Llavero del iPhone y no se sincronizan.</p>

<h2>Correo (opcional, iPhone y Android)</h2>
<p>Si conectas Gmail u Outlook, la app solo lee: busca únicamente los correos de los remitentes de los bancos (avisos de compras, transferencias y extractos), no borra ni marca nada. Esos correos se leen y se procesan en tu teléfono, y la app guarda solo la frase del movimiento. <strong>Outlook</strong> se conecta en la página de Microsoft, con permiso de solo lectura. <strong>Gmail</strong> se conecta por IMAP con una <strong>contraseña de aplicación</strong> que tú creas en tu cuenta de Google solo para MyFinances; la app nunca pide ni guarda tu contraseña de Gmail.</p>
<p>Lo que llega del correo no se envía a ningún servidor del desarrollador ni de terceros, no se usa con inteligencia artificial en la nube, no se usa para publicidad ni se vende. Como el resto de tus datos, se guarda en tu iCloud (iPhone) o en la copia automática de tu cuenta de Google (Android). La contraseña de aplicación de Gmail se guarda cifrada solo en ese teléfono (Llavero del iPhone o Keystore de Android): no va a iCloud, a la copia de Google ni al respaldo.</p>
<p>Puedes desconectar el correo cuando quieras desde Ajustes de la app. Para quitar el acceso del todo, borra la contraseña de aplicación en tu cuenta de Google (Seguridad → Contraseñas de aplicaciones) o quita el permiso en la configuración de seguridad de tu cuenta de Microsoft.</p>

<h2>Extractos en PDF</h2>
<p>Los extractos que importas (o que llegan a tu correo, si lo autorizas) se abren y se leen en tu teléfono. Si un extracto tiene clave, puedes guardarla para los próximos: queda cifrada solo en tu teléfono (en el Llavero del iPhone) y puedes borrarla en Ajustes.</p>

<h2>Inteligencia artificial</h2>
<p>Cuando un extracto tiene un formato que la app no conoce, el iPhone puede leerlo con la inteligencia artificial de Apple, <strong>dentro del propio iPhone</strong>. MyFinances no usa inteligencia artificial en la nube.</p>

<h2>Compartir formato (opcional)</h2>
<p>Cuando registras a mano un aviso o correo de un banco que la app no reconoce, puede preguntarte si quieres compartir su formato para que la app lo reconozca sola en el futuro. Solo se envía si tocas «Enviar», después de mostrarte el texto exacto. Antes de enviarlo, la app <strong>quita montos, números, nombres de personas y comercios, correos, llaves, documentos, teléfonos, direcciones y tu nombre</strong>; queda solo la forma de la frase (por ejemplo «Compraste [monto] en [nombre]»). Se envía junto con el nombre o dominio del banco, el sistema (iPhone o Android) y la versión de la app, a una hoja de cálculo del desarrollador en Google (Google Apps Script). No lleva ningún dato que te identifique. Puedes elegir «No volver a preguntar».</p>

<h2>Catálogo de bancos</h2>
<p>Una vez al día, la app descarga de este sitio la lista pública de formatos de los bancos, firmada por el desarrollador, para reconocer correos nuevos sin actualizar la app. Esa descarga no lleva ningún dato tuyo.</p>

<h2>Tasa de cambio</h2>
<p>Para mostrar los dólares en pesos, la app consulta la TRM oficial en datos.gov.co. Esa consulta no incluye ningún dato tuyo.</p>

<h2>En Android</h2>
<p>Tus cuentas, movimientos, extractos e inversiones se guardan en el almacenamiento privado de la app en tu teléfono. Si tienes activa la copia de seguridad de Google en el teléfono, Android guarda una copia automática de la app en <strong>tu propia cuenta de Google</strong>, <strong>cifrada de punta a punta</strong> con el bloqueo de pantalla (PIN, patrón o contraseña): ni Google ni el desarrollador pueden leerla, y si el teléfono no puede cifrarla, no se sube. Esa copia vuelve sola al instalar la app en un teléfono nuevo. No incluye las sesiones del correo ni las claves de los extractos. Además puedes crear un respaldo, un archivo cifrado con una contraseña que tú eliges y que guardas donde quieras.</p>
<p><strong>Lectura de notificaciones (opcional).</strong> Solo si la activas, después de un aviso que explica qué hace, la app lee las notificaciones de las apps de tus bancos (por ejemplo Bancolombia, Nequi, Nu, Davivienda) y los SMS que vengan de un banco, para registrar compras y transferencias. Las notificaciones de cualquier otra app se ignoran y no se guardan. Todo se procesa en tu teléfono. Puedes apagarla cuando quieras en los ajustes del teléfono.</p>
<p><strong>Traducción de categorías.</strong> Los nombres de las categorías que creas se traducen a los otros idiomas dentro del teléfono con ML Kit de Google. Esa biblioteca descarga el modelo del idioma y envía a Google datos técnicos de diagnóstico (modelo del teléfono, versión del sistema y de la app, rendimiento y errores), cifrados; no envía tus textos ni tus datos financieros.</p>

<h2>Notificaciones</h2>
<p>Los avisos (pagos de tarjeta, presupuestos, extractos) se generan en tu teléfono.</p>

<h2>Borrar tus datos</h2>
<p><strong>iPhone:</strong> borra la app. Si usaste iCloud, ve a Ajustes del iPhone → tu nombre → iCloud → Administrar almacenamiento → MyFinances → Eliminar datos.</p>
<p><strong>Android:</strong> desinstala la app o ve a Ajustes del teléfono → Apps → MyFinances → Almacenamiento → Borrar datos. La copia automática se puede borrar en la app Google Drive → Copias de seguridad.</p>

<h2>Menores de edad</h2>
<p>MyFinances no está dirigida a menores de 13 años.</p>

<h2>Cambios y contacto</h2>
<p>Si esta política cambia, se publicará aquí con la nueva fecha. Para preguntas, escribe en <a href="../soporte/">Soporte</a>.</p>
""",
"en": f"""
<h1>Privacy policy</h1>
<p class="lead">In short: <strong>MyFinances does not collect your financial data.</strong> There are no developer servers with your information, user accounts, ads, analytics or tracking. The developer cannot see your accounts or transactions. The only thing that can reach the developer is text without personal data that you choose to send with "Share format" (see below).</p>

<h2>Where your data is stored (iPhone)</h2>
<p>Your accounts, transactions, statements, investments and budgets are stored on your iPhone, protected by the device's encryption. If iCloud is on, the app automatically saves <strong>everything</strong> in <strong>your own iCloud</strong> (CloudKit private database), which only you can read, and syncs it with your other devices using the same Apple Account, including what comes from email. Statement passwords and email sessions are stored in the iPhone Keychain and are not synced.</p>

<h2>Email (optional, iPhone and Android)</h2>
<p>If you connect Gmail or Outlook, the app only reads: it looks only for emails from bank senders (purchase, transfer and statement notices) and never deletes or marks anything. Those emails are read and processed on your phone, and the app keeps only the transaction sentence. <strong>Outlook</strong> is connected on Microsoft's page with read-only access. <strong>Gmail</strong> is connected over IMAP with an <strong>app password</strong> you create in your Google account just for MyFinances; the app never asks for or stores your Gmail password.</p>
<p>What comes from email is not sent to any developer or third-party server, not used with cloud AI, not used for ads and not sold. Like the rest of your data, it is saved in your iCloud (iPhone) or in your Google account's automatic backup (Android). The Gmail app password is stored encrypted only on that phone (iPhone Keychain or Android Keystore): it does not go to iCloud, the Google backup or your backup file.</p>
<p>You can disconnect email at any time in the app's Settings. To remove access completely, delete the app password in your Google account (Security → App passwords) or remove access in your Microsoft account security settings.</p>

<h2>PDF statements</h2>
<p>Statements you import (or that arrive in your email, if you allow it) are opened and read on your phone. If a statement has a password, you can save it for the next ones: it stays encrypted on your phone only (in the iPhone Keychain) and you can delete it in Settings.</p>

<h2>Artificial intelligence</h2>
<p>When a statement has a format the app doesn't know, the iPhone can read it with Apple's artificial intelligence, <strong>on the iPhone itself</strong>. MyFinances does not use cloud AI.</p>

<h2>Share format (optional)</h2>
<p>When you manually add a bank notice or email the app doesn't recognize, it may ask whether you want to share its format so the app recognizes it on its own in the future. It is only sent if you tap "Send", after showing you the exact text. Before sending, the app <strong>removes amounts, numbers, names of people and merchants, emails, keys, ID numbers, phone numbers, addresses and your name</strong>; only the shape of the sentence remains (for example "You bought [amount] at [name]"). It is sent with the bank's name or domain, the system (iPhone or Android) and the app version, to a developer spreadsheet on Google (Google Apps Script). It carries no data that identifies you. You can choose "Don't ask again".</p>

<h2>Bank catalog</h2>
<p>Once a day, the app downloads from this site the public list of bank formats, signed by the developer, to recognize new emails without updating the app. That download carries none of your data.</p>

<h2>Exchange rate</h2>
<p>To show dollars in pesos, the app checks the official exchange rate (TRM) at datos.gov.co. That request includes none of your data.</p>

<h2>On Android</h2>
<p>Your accounts, transactions, statements and investments are stored in the app's private storage on your phone. If Google backup is on for your phone, Android keeps an automatic backup of the app in <strong>your own Google account</strong>, <strong>end-to-end encrypted</strong> with your screen lock (PIN, pattern or password): neither Google nor the developer can read it, and if the phone can't encrypt it, it isn't uploaded. That backup comes back by itself when you install the app on a new phone. It doesn't include email sessions or statement passwords. You can also create a backup file encrypted with a password you choose and save it wherever you want.</p>
<p><strong>Reading notifications (optional).</strong> Only if you turn it on, after a notice that explains what it does, the app reads notifications from your banks' apps (for example Bancolombia, Nequi, Nu, Davivienda) and SMS that come from a bank, to record purchases and transfers. Notifications from any other app are ignored and not stored. Everything is processed on your phone. You can turn it off at any time in your phone's settings.</p>
<p><strong>Category translation.</strong> The names of categories you create are translated into the other languages on the phone with Google's ML Kit. That library downloads the language model and sends Google technical diagnostic data (phone model, system and app version, performance and errors), encrypted; it does not send your texts or your financial data.</p>

<h2>Notifications</h2>
<p>Alerts (card payments, budgets, statements) are generated on your phone.</p>

<h2>Deleting your data</h2>
<p><strong>iPhone:</strong> delete the app. If you used iCloud, go to iPhone Settings → your name → iCloud → Manage Storage → MyFinances → Delete Data.</p>
<p><strong>Android:</strong> uninstall the app or go to phone Settings → Apps → MyFinances → Storage → Clear data. The automatic backup can be deleted in the Google Drive app → Backups.</p>

<h2>Children</h2>
<p>MyFinances is not directed to children under 13.</p>

<h2>Changes and contact</h2>
<p>If this policy changes, it will be posted here with the new date. For questions, write via <a href="../support/">Support</a>.</p>
""",
"pt": f"""
<h1>Política de privacidade</h1>
<p class="lead">Resumo: <strong>o MyFinances não coleta seus dados financeiros.</strong> Não há servidores próprios com suas informações, contas de usuário, publicidade, análise nem rastreamento. O desenvolvedor não pode ver suas contas nem suas movimentações. A única coisa que pode chegar a ele é o texto sem dados pessoais que você decidir enviar com «Compartilhar formato» (veja abaixo).</p>

<h2>Onde seus dados ficam (iPhone)</h2>
<p>Suas contas, movimentações, extratos, investimentos e orçamentos ficam no seu iPhone, protegidos pela criptografia do aparelho. Se o iCloud estiver ativo, o app salva <strong>tudo</strong> automaticamente no <strong>seu próprio iCloud</strong> (banco de dados privado do CloudKit), que só você pode ler, e sincroniza com seus outros dispositivos com a mesma conta Apple, inclusive o que chega do e-mail. As senhas dos extratos e as sessões do e-mail ficam nas Chaves do iPhone e não são sincronizadas.</p>

<h2>E-mail (opcional, iPhone e Android)</h2>
<p>Se você conectar o Gmail ou o Outlook, o app só lê: busca apenas os e-mails dos remetentes dos bancos (avisos de compras, transferências e extratos) e não apaga nem marca nada. Esses e-mails são lidos e processados no seu telefone, e o app guarda só a frase da movimentação. O <strong>Outlook</strong> é conectado na página da Microsoft, com acesso somente leitura. O <strong>Gmail</strong> é conectado por IMAP com uma <strong>senha de app</strong> que você cria na sua conta do Google só para o MyFinances; o app nunca pede nem guarda sua senha do Gmail.</p>
<p>O que chega do e-mail não é enviado a nenhum servidor do desenvolvedor nem de terceiros, não é usado com inteligência artificial na nuvem, não é usado para publicidade nem vendido. Como o resto dos seus dados, fica no seu iCloud (iPhone) ou no backup automático da sua conta do Google (Android). A senha de app do Gmail fica criptografada só nesse telefone (Chaves do iPhone ou Keystore do Android): não vai para o iCloud, para o backup do Google nem para o arquivo de backup.</p>
<p>Você pode desconectar o e-mail quando quiser nos Ajustes do app. Para remover o acesso por completo, apague a senha de app na sua conta do Google (Segurança → Senhas de app) ou remova o acesso nas configurações de segurança da sua conta da Microsoft.</p>

<h2>Extratos em PDF</h2>
<p>Os extratos que você importa (ou que chegam ao seu e-mail, se você autorizar) são abertos e lidos no seu telefone. Se um extrato tiver senha, você pode guardá-la para os próximos: ela fica criptografada só no seu telefone (nas Chaves do iPhone) e você pode apagá-la nos Ajustes.</p>

<h2>Inteligência artificial</h2>
<p>Quando um extrato tem um formato que o app não conhece, o iPhone pode lê-lo com a inteligência artificial da Apple, <strong>dentro do próprio iPhone</strong>. O MyFinances não usa inteligência artificial na nuvem.</p>

<h2>Compartilhar formato (opcional)</h2>
<p>Quando você registra à mão um aviso ou e-mail de um banco que o app não reconhece, ele pode perguntar se você quer compartilhar o formato para reconhecê-lo sozinho no futuro. Só é enviado se você tocar em «Enviar», depois de ver o texto exato. Antes do envio, o app <strong>remove valores, números, nomes de pessoas e estabelecimentos, e-mails, chaves, documentos, telefones, endereços e o seu nome</strong>; fica só a forma da frase (por exemplo «Você comprou [valor] em [nome]»). É enviado com o nome ou domínio do banco, o sistema (iPhone ou Android) e a versão do app, para uma planilha do desenvolvedor no Google (Google Apps Script). Não leva nenhum dado que identifique você. Você pode escolher «Não perguntar de novo».</p>

<h2>Catálogo de bancos</h2>
<p>Uma vez por dia, o app baixa deste site a lista pública de formatos dos bancos, assinada pelo desenvolvedor, para reconhecer e-mails novos sem atualizar o app. Esse download não leva nenhum dado seu.</p>

<h2>Câmbio</h2>
<p>Para mostrar os dólares em pesos, o app consulta a taxa oficial (TRM) em datos.gov.co. Essa consulta não inclui nenhum dado seu.</p>

<h2>No Android</h2>
<p>Suas contas, movimentações, extratos e investimentos ficam no armazenamento privado do app no seu telefone. Se o backup do Google estiver ativo no telefone, o Android guarda um backup automático do app na <strong>sua própria conta do Google</strong>, <strong>criptografado de ponta a ponta</strong> com o bloqueio de tela (PIN, padrão ou senha): nem o Google nem o desenvolvedor conseguem lê-lo, e se o telefone não puder criptografá-lo, ele não é enviado. Esse backup volta sozinho ao instalar o app em um telefone novo. Não inclui as sessões do e-mail nem as senhas dos extratos. Além disso, você pode criar um backup, um arquivo criptografado com uma senha que você escolhe e guarda onde quiser.</p>
<p><strong>Leitura de notificações (opcional).</strong> Só se você ativar, depois de um aviso que explica o que faz, o app lê as notificações dos apps dos seus bancos (por exemplo Bancolombia, Nequi, Nu, Davivienda) e os SMS que vierem de um banco, para registrar compras e transferências. Notificações de qualquer outro app são ignoradas e não são guardadas. Tudo é processado no seu telefone. Você pode desativá-la quando quiser nas configurações do telefone.</p>
<p><strong>Tradução de categorias.</strong> Os nomes das categorias que você cria são traduzidos para os outros idiomas no próprio telefone com o ML Kit do Google. Essa biblioteca baixa o modelo do idioma e envia ao Google dados técnicos de diagnóstico (modelo do telefone, versão do sistema e do app, desempenho e erros), criptografados; não envia seus textos nem seus dados financeiros.</p>

<h2>Notificações</h2>
<p>Os avisos (pagamentos de cartão, orçamentos, extratos) são gerados no seu telefone.</p>

<h2>Apagar seus dados</h2>
<p><strong>iPhone:</strong> apague o app. Se você usou o iCloud, vá em Ajustes do iPhone → seu nome → iCloud → Gerenciar armazenamento → MyFinances → Apagar dados.</p>
<p><strong>Android:</strong> desinstale o app ou vá em Configurações do telefone → Apps → MyFinances → Armazenamento → Limpar dados. O backup automático pode ser apagado no app Google Drive → Backups.</p>

<h2>Menores de idade</h2>
<p>O MyFinances não é direcionado a menores de 13 anos.</p>

<h2>Alterações e contato</h2>
<p>Se esta política mudar, será publicada aqui com a nova data. Para dúvidas, escreva em <a href="../suporte/">Suporte</a>.</p>
""",
}

SUPPORT = {
"es": f"""
<h1>Soporte</h1>
<p class="lead">¿Algo no funciona o tienes una idea? <a class="button" href="{CONTACT}">Escríbenos</a></p>
<p class="note">O escribe a {EMAIL}. No incluyas datos personales, números de cuenta ni capturas con tus saldos.</p>

<h2>Preguntas frecuentes</h2>
<details><summary>¿En qué teléfonos funciona?</summary><p>En iPhone, desde la App Store. La versión para Android está en camino.</p></details>
<details><summary>¿Qué bancos funcionan?</summary><p>Los principales bancos de Colombia: Bancolombia, Nequi, Davivienda, Nu, BBVA, Banco de Bogotá, Lulo Bank, Banco Falabella, Banco Caja Social, AV Villas y Banco de Occidente. Los avisos que la app ya conoce entran solos; los demás quedan “por revisar” para registrarlos con un toque. La lista de bancos se actualiza sola, sin actualizar la app.</p></details>
<details><summary>¿Cómo entran mis movimientos?</summary><p>De cuatro formas: los correos de tu banco (Gmail u Outlook), las notificaciones de tu banco (en Android), los extractos en PDF y a mano, incluido el efectivo.</p></details>
<details><summary>¿Puedo conectar Gmail y Outlook al mismo tiempo?</summary><p>Sí. En Ajustes → Correo conecta los dos; la app revisa cada uno por separado y un mismo movimiento no se duplica.</p></details>
<details><summary>¿La app puede leer mi correo sin permiso?</summary><p>No. Solo después de que conectes tu cuenta, con acceso de solo lectura, y únicamente los correos de los bancos. Tu clave la escribes en la página de Google o Microsoft, nunca en la app. Puedes desconectarlo desde Ajustes → Correo.</p></details>
<details><summary>¿Qué es “Por revisar”?</summary><p>Son avisos o correos del banco que la app no entendió del todo. Tócalos y regístralos a mano: la app aprende esa forma y las siguientes veces entran solas a la cuenta que elegiste.</p></details>
<details><summary>¿Qué es “Compartir formato”?</summary><p>Después de registrar a mano un aviso nuevo, la app te pregunta si quieres enviarnos su forma, sin montos, números, nombres ni comercios, para que la app lo reconozca para todos. Es opcional y puedes decir “No volver a preguntar”. Lo que viene de Gmail nunca se comparte.</p></details>
<details><summary>¿Cómo importo un extracto?</summary><p>Comparte el PDF del extracto con MyFinances desde Archivos o Correo, o usa el botón de importar dentro de la app. Si el PDF tiene clave, la app te la pide y la guarda cifrada en el teléfono. Si lo autorizas, también lee los extractos que llegan a tu correo.</p></details>
<details><summary>¿Cómo funcionan las alertas de dólar?</summary><p>En Inversiones → Dólar hoy → Alertas, elige si quieres que te avisemos cuando la TRM suba de un valor, baje de otro o cambie más de un porcentaje en el día. Se revisan al abrir la app y varias veces al día, y cada alerta avisa una vez por día.</p></details>
<details><summary>¿Cómo paso mis datos a otro iPhone?</summary><p>Con iCloud activo se sincronizan solos. También puedes ir a Ajustes → Datos → Respaldo completo, guardar el archivo y restaurarlo en el otro teléfono.</p></details>
<details><summary>¿Y a otro Android?</summary><p>Si el teléfono tiene activa la copia de seguridad de Google, al instalar MyFinances en el teléfono nuevo tus datos vuelven solos (Gmail y Outlook se vuelven a conectar). También sirve el respaldo de Ajustes.</p></details>
<details><summary>¿La app usa inteligencia artificial?</summary><p>Solo la de Apple que funciona dentro de tu iPhone, para leer extractos que ningún lector reconoce. Todo ocurre en el teléfono: no se envía nada a ningún servidor.</p></details>
<details><summary>¿Cómo borro todo?</summary><p>Mira la sección “Borrar tus datos” de la <a href="../privacidad/">política de privacidad</a>.</p></details>
""",
"en": f"""
<h1>Support</h1>
<p class="lead">Something not working, or have an idea? <a class="button" href="{CONTACT}">Contact us</a></p>
<p class="note">Or write to {EMAIL}. Don't include personal data, account numbers or screenshots showing your balances.</p>

<h2>Frequently asked questions</h2>
<details><summary>Which phones does it work on?</summary><p>iPhone, from the App Store. The Android version is on its way.</p></details>
<details><summary>Which banks work?</summary><p>Colombia's main banks: Bancolombia, Nequi, Davivienda, Nu, BBVA, Banco de Bogotá, Lulo Bank, Banco Falabella, Banco Caja Social, AV Villas and Banco de Occidente. Alerts the app already knows are added automatically; the rest stay “to review” so you can record them with one tap. The bank list updates by itself, without updating the app.</p></details>
<details><summary>How do my transactions get in?</summary><p>Four ways: your bank's emails (Gmail or Outlook), your bank's notifications (on Android), PDF statements, and by hand, including cash.</p></details>
<details><summary>Can I connect Gmail and Outlook at the same time?</summary><p>Yes. In Settings → Email connect both; the app checks each one separately and the same transaction is never duplicated.</p></details>
<details><summary>Can the app read my email without permission?</summary><p>No. Only after you connect your account, with read-only access, and only the banks' emails. You type your password on Google's or Microsoft's page, never in the app. You can disconnect it from Settings → Email.</p></details>
<details><summary>What is “To review”?</summary><p>Bank alerts or emails the app didn't fully understand. Tap them and record them by hand: the app learns that format and next time they go straight to the account you chose.</p></details>
<details><summary>What is “Share format”?</summary><p>After you record a new alert by hand, the app asks if you want to send us its format, without amounts, numbers, names or merchants, so the app recognizes it for everyone. It's optional and you can choose “Don't ask again”. Anything from Gmail is never shared.</p></details>
<details><summary>How do I import a statement?</summary><p>Share the statement PDF with MyFinances from Files or Mail, or use the import button in the app. If the PDF has a password, the app asks for it and stores it encrypted on the phone. If you allow it, it also reads the statements that arrive in your email.</p></details>
<details><summary>How do dollar alerts work?</summary><p>In Investments → Dollar today → Alerts, choose whether to be notified when the exchange rate (TRM) goes above a value, drops below another, or moves more than a percentage in a day. They're checked when you open the app and several times a day, and each alert notifies once a day.</p></details>
<details><summary>How do I move my data to another iPhone?</summary><p>With iCloud on, it syncs by itself. You can also go to Settings → Data → Full backup, save the file and restore it on the other phone.</p></details>
<details><summary>And to another Android?</summary><p>If Google backup is on, your data comes back by itself when you install MyFinances on the new phone (you reconnect Gmail and Outlook). The backup in Settings also works.</p></details>
<details><summary>Does the app use artificial intelligence?</summary><p>Only Apple's on-device AI on your iPhone, to read statements no reader recognizes. Everything happens on the phone: nothing is sent to any server.</p></details>
<details><summary>How do I delete everything?</summary><p>See the “Delete your data” section of the <a href="../privacy/">privacy policy</a>.</p></details>
""",
"pt": f"""
<h1>Suporte</h1>
<p class="lead">Algo não funciona ou tem uma ideia? <a class="button" href="{CONTACT}">Fale conosco</a></p>
<p class="note">Ou escreva para {EMAIL}. Não inclua dados pessoais, números de conta nem capturas com seus saldos.</p>

<h2>Perguntas frequentes</h2>
<details><summary>Em quais celulares funciona?</summary><p>No iPhone, pela App Store. A versão para Android está a caminho.</p></details>
<details><summary>Quais bancos funcionam?</summary><p>Os principais bancos da Colômbia: Bancolombia, Nequi, Davivienda, Nu, BBVA, Banco de Bogotá, Lulo Bank, Banco Falabella, Banco Caja Social, AV Villas e Banco de Occidente. Os avisos que o app já conhece entram sozinhos; os demais ficam “para revisar” para você registrá-los com um toque. A lista de bancos se atualiza sozinha, sem atualizar o app.</p></details>
<details><summary>Como entram minhas movimentações?</summary><p>De quatro formas: os e-mails do seu banco (Gmail ou Outlook), as notificações do seu banco (no Android), os extratos em PDF e à mão, incluindo dinheiro em espécie.</p></details>
<details><summary>Posso conectar Gmail e Outlook ao mesmo tempo?</summary><p>Sim. Em Ajustes → E-mail conecte os dois; o app verifica cada um separadamente e uma mesma movimentação não é duplicada.</p></details>
<details><summary>O app pode ler meu e-mail sem permissão?</summary><p>Não. Só depois que você conectar sua conta, com acesso somente leitura, e apenas os e-mails dos bancos. Sua senha você digita na página do Google ou da Microsoft, nunca no app. Você pode desconectar em Ajustes → E-mail.</p></details>
<details><summary>O que é “Para revisar”?</summary><p>São avisos ou e-mails do banco que o app não entendeu totalmente. Toque neles e registre à mão: o app aprende esse formato e, nas próximas vezes, eles entram sozinhos na conta que você escolheu.</p></details>
<details><summary>O que é “Compartilhar formato”?</summary><p>Depois que você registra à mão um aviso novo, o app pergunta se você quer nos enviar o formato dele, sem valores, números, nomes nem estabelecimentos, para que o app o reconheça para todos. É opcional e você pode escolher “Não perguntar de novo”. O que vem do Gmail nunca é compartilhado.</p></details>
<details><summary>Como importo um extrato?</summary><p>Compartilhe o PDF do extrato com o MyFinances pelo Arquivos ou Mail, ou use o botão de importar no app. Se o PDF tiver senha, o app a pede e a guarda criptografada no telefone. Se você autorizar, ele também lê os extratos que chegam ao seu e-mail.</p></details>
<details><summary>Como funcionam os alertas do dólar?</summary><p>Em Investimentos → Dólar hoje → Alertas, escolha ser avisado quando a TRM subir de um valor, cair abaixo de outro ou mudar mais de uma porcentagem no dia. Eles são verificados ao abrir o app e várias vezes ao dia, e cada alerta avisa uma vez por dia.</p></details>
<details><summary>Como passo meus dados para outro iPhone?</summary><p>Com o iCloud ativo, eles se sincronizam sozinhos. Você também pode ir em Ajustes → Dados → Backup completo, salvar o arquivo e restaurá-lo no outro telefone.</p></details>
<details><summary>E para outro Android?</summary><p>Se o backup do Google estiver ativo, seus dados voltam sozinhos ao instalar o MyFinances no telefone novo (o Gmail e o Outlook são conectados de novo). O backup dos Ajustes também funciona.</p></details>
<details><summary>O app usa inteligência artificial?</summary><p>Só a da Apple que funciona dentro do seu iPhone, para ler extratos que nenhum leitor reconhece. Tudo acontece no telefone: nada é enviado a nenhum servidor.</p></details>
<details><summary>Como apago tudo?</summary><p>Veja a seção “Apagar seus dados” da <a href="../privacidade/">política de privacidade</a>.</p></details>
""",
}




def rel(from_path: str, to_path: str) -> str:
    depth = from_path.count("/")
    return "../" * depth + to_path


APP_STORE = "https://apps.apple.com/co/app/myfinances-co/id6837031826"

# Textos de la página principal.
HOME = {
"es": {
    "title": "App de finanzas personales",
    "h1": "Tu plata,<br>en orden.",
    "p1": "MyFinances es una app de finanzas personales para iPhone y Android. Cuentas, tarjetas, efectivo e inversiones en un solo lugar, en pesos y en dólares (con la TRM oficial). Tus datos se quedan en tu teléfono: sin servidores y sin cuentas que crear.",
    "cta": "Descárgala en el App Store", "how": "Cómo funciona ↓",
    "h2": "Sin escribir<br>nada.",
    "p2": "Los avisos de compras, transferencias y depósitos que te manda tu banco se vuelven movimientos solos.",
    "p2b": "Conecta Gmail u Outlook en modo solo lectura. La app busca únicamente los correos de tus bancos.",
    "tx_sub": "Nequi · hoy", "tag": "Desde el correo",
    "h3": "Extractos<br>que cuadran.",
    "p3": "Importa el PDF de tu banco y la app lo concilia con tus movimientos. Presupuestos por categoría, pagos programados y aviso antes de la fecha de pago de tus tarjetas.",
    "pdf": "PDF · Extracto",
    "h4": "Se queda<br>en tu teléfono.",
    "p4": "Sin servidores, sin publicidad, sin rastreo. El desarrollador no puede ver tus cuentas ni tus movimientos.",
    "chips": ["Sin servidores", "Sin anuncios", "Face ID", "Respaldo cifrado"],
    "gmail": "<strong>Gmail (opcional).</strong> Si conectas Gmail, MyFinances lo lee por IMAP con una <strong>contraseña de aplicación</strong> que creas en tu cuenta de Google solo para la app (nunca tu contraseña de Gmail). Lee, en tu teléfono, únicamente los correos de los remitentes de tus bancos (avisos de compras, transferencias, depósitos y extractos) y los convierte en movimientos; no borra ni marca nada. No se envían a ningún servidor del desarrollador, no se usan para publicidad ni para entrenar IA, y ninguna persona los lee. Puedes desconectar Gmail en Ajustes y borrar la contraseña en Google cuando quieras. Detalles en la <a href=\"{privacy}\">política de privacidad</a>.",
    "made": "Hecho en Colombia",
},
"en": {
    "title": "Personal finance app",
    "h1": "Your money,<br>in order.",
    "p1": "MyFinances is a personal finance app for iPhone and Android. Accounts, cards, cash and investments in one place, in Colombian pesos and US dollars (with the official exchange rate). Your data stays on your phone: no servers and no accounts to create.",
    "cta": "Download on the App Store", "how": "How it works ↓",
    "h2": "No typing<br>needed.",
    "p2": "The purchase, transfer and deposit alerts your bank sends you turn into transactions on their own.",
    "p2b": "Connect Gmail or Outlook with read-only access. The app only looks for emails from your banks.",
    "tx_sub": "Nequi · today", "tag": "From email",
    "h3": "Statements<br>that add up.",
    "p3": "Import your bank's PDF statement and the app reconciles it with your transactions. Budgets by category, scheduled payments and reminders before your credit card due dates.",
    "pdf": "PDF · Statement",
    "h4": "It stays<br>on your phone.",
    "p4": "No servers, no ads, no tracking. The developer can't see your accounts or transactions.",
    "chips": ["No servers", "No ads", "Face ID", "Encrypted backup"],
    "gmail": "<strong>Gmail (optional).</strong> If you connect Gmail, MyFinances reads it over IMAP with an <strong>app password</strong> you create in your Google account just for the app (never your Gmail password). On your phone, it reads only the emails sent by your banks (purchase, transfer and deposit alerts and statements) and turns them into transactions; it never deletes or marks anything. Nothing is sent to any developer server, used for ads or to train AI, and no person reads it. You can disconnect Gmail in Settings and delete the password in Google at any time. Details in the <a href=\"{privacy}\">privacy policy</a>.",
    "made": "Made in Colombia",
},
"pt": {
    "title": "App de finanças pessoais",
    "h1": "Seu dinheiro,<br>em ordem.",
    "p1": "MyFinances é um app de finanças pessoais para iPhone e Android. Contas, cartões, dinheiro e investimentos em um só lugar, em pesos colombianos e dólares (com a taxa de câmbio oficial). Seus dados ficam no seu telefone: sem servidores e sem contas para criar.",
    "cta": "Baixe na App Store", "how": "Como funciona ↓",
    "h2": "Sem digitar<br>nada.",
    "p2": "Os alertas de compras, transferências e depósitos que seu banco envia viram movimentações sozinhos.",
    "p2b": "Conecte o Gmail ou o Outlook com acesso somente leitura. O app procura apenas os e-mails dos seus bancos.",
    "tx_sub": "Nequi · hoje", "tag": "Do e-mail",
    "h3": "Extratos<br>que batem.",
    "p3": "Importe o PDF do seu banco e o app o concilia com suas movimentações. Orçamentos por categoria, pagamentos programados e lembrete antes do vencimento dos cartões.",
    "pdf": "PDF · Extrato",
    "h4": "Fica<br>no seu telefone.",
    "p4": "Sem servidores, sem publicidade, sem rastreamento. O desenvolvedor não pode ver suas contas nem suas movimentações.",
    "chips": ["Sem servidores", "Sem anúncios", "Face ID", "Backup criptografado"],
    "gmail": "<strong>Gmail (opcional).</strong> Se você conectar o Gmail, o MyFinances o lê por IMAP com uma <strong>senha de app</strong> que você cria na sua conta do Google só para o app (nunca sua senha do Gmail). No seu telefone, lê apenas os e-mails dos seus bancos (alertas de compras, transferências, depósitos e extratos) e os transforma em movimentações; não apaga nem marca nada. Nada é enviado a nenhum servidor do desenvolvedor, usado para publicidade ou para treinar IA, e nenhuma pessoa os lê. Você pode desconectar o Gmail nos Ajustes e apagar a senha no Google quando quiser. Detalhes na <a href=\"{privacy}\">política de privacidade</a>.",
    "made": "Feito na Colômbia",
},
}


def topbar(lang: str, key: str) -> str:
    here = PATHS[key][lang]
    nav = "".join(
        f'<a class="{"on" if k == key else ""}" href="{rel(here, PATHS[k][lang])}">{UI[lang][k]}</a>'
        for k in ("privacy", "support"))
    langs = "".join(
        f'<a class="lang{" on" if l == lang else ""}" href="{rel(here, PATHS[key][l])}" hreflang="{l}">{l.upper()}</a>'
        for l in ("es", "en", "pt"))
    return (f'<header class="top" id="top"><a class="brand" href="{rel(here, PATHS["home"][lang])}">'
            f'<img src="{rel(here, "icon.png")}" alt="">MyFinances</a><nav>{nav}<span class="langs">{langs}</span></nav></header>')


def footer(lang: str, key: str) -> str:
    here = PATHS[key][lang]
    links = "".join(f'<a href="{rel(here, PATHS[k][lang])}">{UI[lang][k]}</a>' for k in ("privacy", "support"))
    links += "".join(f'<a href="{rel(here, PATHS[key][l])}" hreflang="{l}">{LANG_NAMES[l]}</a>' for l in ("es", "en", "pt"))
    return (f'<footer class="foot"><a class="brand" href="{rel(here, PATHS["home"][lang])}"><img src="{rel(here, "icon.png")}" alt="">MyFinances</a>'
            f'<div class="links">{links}</div><span class="made">{HOME[lang]["made"]}</span></footer>')


def home(lang: str) -> str:
    t = HOME[lang]
    here = PATHS["home"][lang]
    privacy = rel(here, PATHS["privacy"][lang])
    pill = '<div class="pill"></div>'
    chips = "".join(f"<span>{c}</span>" for c in t["chips"])
    lines = '<div class="line"></div>'
    ok = '<div class="line ok"><i>✓</i><s></s></div>'
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MyFinances · {HOME[lang]['title']}</title>
<meta name="description" content="{UI[lang]['tagline']}">
<link rel="icon" href="{rel(here, 'icon.png')}">
<link rel="stylesheet" href="{rel(here, 'home.css')}">
</head>
<body class="home">
{topbar(lang, "home")}
<nav class="dots" id="dots" aria-hidden="true"><a href="#s1"></a><a href="#s2"></a><a href="#s3"></a><a href="#s4"></a></nav>
<div class="coin" id="coin" aria-hidden="true"></div>
<main>
<section class="s1" id="s1" data-dark="0">
  <div class="copy">
    <div class="num">01</div>
    <h1 class="app">MyFinances</h1>
    <p class="motto">{t['h1']}</p>
    <p>{t['p1']}</p>
    <a class="cta" href="{APP_STORE}">{t['cta']}</a><a class="cta ghost" href="#s2">{t['how']}</a>
  </div>
  <div class="scene" aria-hidden="true">
    <div class="stacks">
      <div class="col float">{pill * 2}</div>
      <div class="col float">{pill * 3}</div>
      <div class="col float"><div class="slot" data-coin="1"></div>{pill * 3}</div>
    </div>
  </div>
</section>
<section class="s2 flip" id="s2" data-dark="1">
  <div class="copy">
    <div class="num">02</div>
    <h2>{t['h2']}</h2>
    <p>{t['p2']}</p>
    <p>{t['p2b']}</p>
  </div>
  <div class="scene" aria-hidden="true">
    <div class="flow">
      <div class="card mail"><div class="from">Nequi</div><div class="subj">Tu comprobante de pago</div>
        <div class="body">Pagaste con Nequi tu factura por $272.810 en Claro Móvil.</div></div>
      <div class="arrow">↓</div>
      <div class="card tx"><div class="ico">N</div>
        <div class="what"><b>Claro Móvil</b><span>{t['tx_sub']}</span><br><span class="tag">{t['tag']}</span></div>
        <div class="amt">−$272.810</div><div class="badge" data-coin="2" data-scale=".5"></div></div>
    </div>
  </div>
</section>
<section class="s3" id="s3" data-dark="1">
  <div class="copy">
    <div class="num">03</div>
    <h2>{t['h3']}</h2>
    <p>{t['p3']}</p>
  </div>
  <div class="scene" aria-hidden="true">
    <div class="sheet"><div class="pdf">PDF</div>{lines * 3}</div>
    <div class="sheet"><div class="pdf">PDF</div>{lines * 4}</div>
    <div class="sheet"><div class="pdf">{t['pdf']}</div>{ok * 3}<div class="line ok" data-coin="3" data-scale=".7"><i>✓</i><s></s></div></div>
  </div>
</section>
<section class="s4 flip" id="s4" data-dark="0">
  <div class="copy">
    <div class="num">04</div>
    <h2>{t['h4']}</h2>
    <p>{t['p4']}</p>
    <div class="chips">{chips}</div>
    <p class="fine">{t['gmail'].format(privacy=privacy)}</p>
  </div>
  <div class="scene" aria-hidden="true">
    <div class="phone"><div class="lock" data-coin="4" data-scale=".6"></div></div>
  </div>
</section>
</main>
{footer(lang, "home")}
<script src="{rel(here, 'home.js')}"></script>
</body>
</html>
"""


SHARED_CSS = """
:root{--blue1:#4C9DF6;--blue2:#2A5BD7;--accent:#3D5AFE;--ink:#0B0B0F;--muted:#5D6275;--peri:#E9EDFF;--mint:#DDF3E6;--green:#0F7A3D;--navy:#0B1440;--coin:#F7CE5B;--coin2:#E4A92C;--pill:#F4F6FF;--pill2:#C9D4FA;
--font:-apple-system,BlinkMacSystemFont,"SF Pro Display","Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:var(--font);color:var(--ink);-webkit-font-smoothing:antialiased;-webkit-text-size-adjust:100%;overflow-x:hidden}
a{color:inherit}
.top{position:fixed;inset:0 0 auto 0;z-index:20;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:16px clamp(16px,4vw,48px)}
.brand{display:flex;align-items:center;gap:10px;font-weight:800;font-size:17px;text-decoration:none;color:#fff;letter-spacing:-.01em}
.brand img{width:30px;height:30px;border-radius:8px;box-shadow:0 4px 12px rgba(0,0,40,.25)}
.top nav{display:flex;gap:6px;align-items:center;flex-wrap:wrap;justify-content:flex-end}
.top nav>a,.langs{font-size:14px;font-weight:600;text-decoration:none;color:#fff;padding:8px 14px;border-radius:999px;background:rgba(255,255,255,.16);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);transition:background .2s,color .2s}
.langs{display:flex;gap:2px;padding:4px}
.langs a{text-decoration:none;padding:4px 8px;border-radius:999px;opacity:.7;font-size:13px}
.langs a.on{opacity:1;background:rgba(255,255,255,.22)}
.top.dark .brand,.top.dark nav>a,.top.dark .langs{color:var(--ink)}
.top.dark nav>a,.top.dark .langs{background:rgba(11,11,15,.06)}
.top.dark .langs a.on{background:rgba(11,11,15,.08)}
.foot{background:var(--navy);color:#fff;display:flex;flex-wrap:wrap;gap:18px 32px;align-items:center;justify-content:space-between;padding:26px clamp(16px,6vw,96px);font-size:14px}
.foot .links{display:flex;gap:20px;flex-wrap:wrap}
.foot .links a{text-decoration:none;opacity:.75}
.foot .links a:hover{opacity:1}
.foot .made{opacity:.5}
@media (max-width:820px){.top{position:absolute}}
@media (max-width:560px){.top nav>a{padding:7px 11px;font-size:13px}.top{padding:12px 16px}.top .langs{display:none}}
"""

HOME_CSS = SHARED_CSS + """
html{scroll-behavior:smooth}
body.home{background:var(--navy)}
section{position:relative;min-height:100svh;display:grid;grid-template-columns:1.05fr 1fr;align-items:center;gap:clamp(24px,5vw,80px);padding:110px clamp(16px,6vw,96px) 90px;overflow:hidden}
section.flip{grid-template-columns:1fr 1.05fr}
section.flip .copy{order:2}
.s1{background:radial-gradient(120% 90% at 80% 20%,#6DB3FF 0%,var(--blue1) 35%,var(--blue2) 100%);color:#fff}
.s2{background:radial-gradient(110% 90% at 20% 30%,#fff 0%,var(--peri) 60%,#DCE3FF 100%)}
.s3{background:radial-gradient(110% 90% at 80% 30%,#F3FBF6 0%,var(--mint) 60%,#CBEBD8 100%)}
.s4{background:radial-gradient(120% 100% at 70% 30%,#1C2A6B 0%,var(--navy) 70%);color:#fff}
.num{font-weight:200;font-size:clamp(72px,11vw,168px);line-height:.85;letter-spacing:-.04em;opacity:.9}
.s2 .num{color:var(--accent)}.s3 .num{color:var(--green)}.s4 .num{color:var(--coin)}
h1,h2{font-weight:800;letter-spacing:-.035em;line-height:1;font-size:clamp(40px,6vw,84px);margin:14px 0 18px}
h1.app{font-size:clamp(22px,2.4vw,30px);letter-spacing:-.01em;margin:18px 0 6px;opacity:.95}
.motto{font-weight:800;letter-spacing:-.035em;line-height:1!important;font-size:clamp(40px,6vw,84px)!important;margin:0 0 18px;opacity:1!important}
.copy p{font-size:clamp(16px,1.5vw,20px);line-height:1.5;max-width:30em;opacity:.88}
.copy p+p{margin-top:12px}
.cta{display:inline-flex;align-items:center;margin-top:28px;padding:14px 22px;border-radius:999px;background:var(--coin);color:var(--ink);font-weight:800;text-decoration:none;box-shadow:0 6px 0 var(--coin2),0 18px 30px rgba(0,0,40,.25);transition:transform .15s}
.cta:hover{transform:translateY(-2px)}
.cta:active{transform:translateY(3px);box-shadow:0 3px 0 var(--coin2),0 10px 20px rgba(0,0,40,.25)}
.ghost{margin-left:10px;background:rgba(255,255,255,.16);color:#fff;box-shadow:none}
.scene{position:relative;height:min(62vh,520px);display:grid;place-items:center;perspective:900px}
.pill,.slot,.coin{width:clamp(70px,8vw,112px);height:clamp(26px,3vw,40px);border-radius:999px}
.pill{background:linear-gradient(180deg,#fff 0%,var(--pill) 55%,#E3E9FF 100%);box-shadow:0 7px 0 var(--pill2),0 14px 26px rgba(10,20,80,.28),inset 0 2px 0 #fff}
.slot{border:2px dashed rgba(255,255,255,.45)}
.stacks{display:flex;align-items:flex-end;gap:clamp(14px,2vw,26px);transform:rotateX(14deg) rotateY(-16deg);transform-style:preserve-3d}
.col{display:flex;flex-direction:column;gap:clamp(8px,1vw,12px)}
.float{animation:bob 6s ease-in-out infinite}
.col:nth-child(2){animation-delay:-2s}.col:nth-child(3){animation-delay:-4s}
@keyframes bob{50%{transform:translateY(-10px)}}
.coin{position:fixed;left:0;top:0;z-index:15;background:linear-gradient(180deg,#FFE58F 0%,var(--coin) 50%,#F0BA3A 100%);box-shadow:0 7px 0 var(--coin2),0 16px 28px rgba(60,30,0,.3),inset 0 2px 0 #FFF3C4;pointer-events:none;will-change:transform;opacity:0;transition:opacity .3s}
.coin.ready{opacity:1}
.flow{display:flex;flex-direction:column;align-items:center;gap:18px;width:100%}
.card{position:relative;background:#fff;border-radius:22px;box-shadow:0 24px 50px rgba(30,40,120,.18);padding:20px 22px;width:min(380px,92%)}
.mail{transform:rotate(-4deg) translateX(-8%)}
.mail .from{font-size:12px;font-weight:700;color:var(--muted)}
.mail .subj{font-size:15px;font-weight:700;margin:6px 0}
.mail .body{font-size:13px;color:var(--muted);line-height:1.45}
.tx{transform:rotate(2deg) translateX(8%);display:flex;align-items:center;gap:14px}
.tx .ico{width:42px;height:42px;border-radius:12px;background:#DA0081;color:#fff;display:grid;place-items:center;font-weight:800}
.tx .what{flex:1}.tx .what b{display:block;font-size:15px}.tx .what span{font-size:12px;color:var(--muted)}
.tx .amt{font-weight:800;font-size:17px}
.tag{display:inline-block;font-size:11px!important;font-weight:700;padding:3px 8px;border-radius:999px;background:var(--peri);color:var(--accent)!important;margin-top:6px;white-space:nowrap}
.badge{position:absolute;right:-14px;top:-16px;width:56px;height:20px}
.arrow{font-size:38px;color:var(--accent);opacity:.45;line-height:1}
.sheet{position:absolute;width:min(250px,60%);aspect-ratio:.77;background:#fff;border-radius:16px;box-shadow:0 24px 50px rgba(10,80,40,.16);padding:20px}
.sheet:nth-child(1){transform:rotate(-10deg) translate(-30%,4%)}
.sheet:nth-child(2){transform:rotate(-3deg) translate(-8%,-2%)}
.sheet:nth-child(3){transform:rotate(5deg) translate(16%,-6%)}
.line{height:9px;border-radius:5px;background:#EDF1EE;margin:12px 0}
.line.ok{background:none;display:flex;align-items:center;gap:8px;height:auto}
.line.ok i{flex:none;width:18px;height:18px;border-radius:50%;background:var(--green);color:#fff;font-style:normal;font-size:11px;display:grid;place-items:center}
.line.ok s{flex:1;height:9px;border-radius:5px;background:#EDF1EE}
.pdf{font-size:12px;font-weight:800;color:#C4261B}
.phone{width:min(230px,56%);aspect-ratio:.49;border-radius:40px;background:linear-gradient(160deg,#27357D,#121B4D);box-shadow:inset 0 0 0 8px #0A0F2C,0 30px 60px rgba(0,0,0,.45);display:grid;place-items:center;transform:rotateY(-14deg) rotateX(8deg)}
.lock{width:64px;height:54px;border-radius:14px;background:var(--coin);position:relative;box-shadow:0 6px 0 var(--coin2)}
.lock:before{content:"";position:absolute;left:50%;top:-30px;width:38px;height:40px;transform:translateX(-50%);border:8px solid #E8ECFF;border-bottom:none;border-radius:22px 22px 0 0}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
.chips span{font-size:13px;font-weight:600;padding:8px 12px;border-radius:999px;background:rgba(255,255,255,.1)}
.copy p.fine{font-size:13px;opacity:.65;margin-top:22px;max-width:42em}
.fine a{color:var(--coin)}
.fine code{font-size:12px}
.dots{position:fixed;right:clamp(10px,2vw,28px);top:50%;transform:translateY(-50%);z-index:20;display:flex;flex-direction:column;gap:10px}
.dots a{width:8px;height:8px;border-radius:50%;background:#fff;opacity:.3}
.dots a.on{opacity:1}
.dots.dark a{background:var(--ink)}
@media (max-width:820px){
  section,section.flip{grid-template-columns:1fr;padding-top:96px;min-height:auto;gap:8px}
  section.flip .copy{order:0}
  .scene{height:340px}
  .dots{display:none}
  .ghost{margin-left:0;margin-top:12px}
}
@media (prefers-reduced-motion:reduce){.float{animation:none}html{scroll-behavior:auto}}
"""

HOME_JS = """// La moneda amarilla del ícono viaja de sección en sección al hacer scroll.
(function () {
  var coin = document.getElementById('coin'), top = document.getElementById('top'), dots = document.getElementById('dots');
  var targets = [1, 2, 3, 4].map(function (i) { return document.querySelector('[data-coin="' + i + '"]'); });
  var sections = Array.prototype.slice.call(document.querySelectorAll('main section'));
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function center(el) { var r = el.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2 }; }
  function frame() {
    var vh = innerHeight, cw = coin.offsetWidth, ch = coin.offsetHeight, p = 0;
    sections.forEach(function (s, i) {
      var r = s.getBoundingClientRect();
      if (r.top <= vh * 0.5) p = i + Math.min(1, Math.max(0, (vh * 0.5 - r.top) / r.height));
    });
    p = Math.min(3, Math.max(0, p - 0.5));
    var i = Math.floor(p), j = Math.min(3, i + 1), t = p - i;
    if (reduce) t = Math.round(t);
    var e = t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
    var a = center(targets[i]), b = center(targets[j]);
    var x = a.x + (b.x - a.x) * e, y = a.y + (b.y - a.y) * e - Math.sin(Math.PI * e) * vh * 0.18;
    var sa = +(targets[i].dataset.scale || 1), sb = +(targets[j].dataset.scale || 1), s = sa + (sb - sa) * e;
    coin.style.transform = 'translate(' + (x - cw / 2) + 'px,' + (y - ch / 2) + 'px) rotate(' + (Math.sin(Math.PI * e) * -18) + 'deg) scale(' + s + ')';
    var k = Math.min(3, Math.round(p)), dark = sections[k].dataset.dark === '1';
    top.classList.toggle('dark', dark); dots.classList.toggle('dark', dark);
    Array.prototype.forEach.call(dots.children, function (d, n) { d.classList.toggle('on', n === k); });
    coin.classList.add('ready');
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
})();
"""

PAGE_CSS = SHARED_CSS + """
body.page{background:var(--peri);font-size:17px;line-height:1.65}
body.page .top{position:absolute}
.band{background:radial-gradient(120% 140% at 85% 0%,#6DB3FF 0%,var(--blue1) 40%,var(--blue2) 100%);color:#fff;padding:118px 0 112px;position:relative;overflow:hidden}
.band:after{content:"";position:absolute;right:clamp(16px,8vw,140px);bottom:96px;width:150px;height:56px;border-radius:999px;background:linear-gradient(180deg,#FFE58F,var(--coin) 50%,#F0BA3A);box-shadow:0 8px 0 var(--coin2),0 18px 30px rgba(60,30,0,.25);transform:rotate(-8deg);opacity:.95}
.wide{max-width:1180px;margin:0 auto;padding:0 clamp(16px,4vw,48px)}
.band .num{font-weight:200;font-size:clamp(48px,7vw,92px);line-height:.85;letter-spacing:-.04em;opacity:.85}
.band h1{font-weight:800;letter-spacing:-.035em;line-height:1.02;font-size:clamp(36px,5.5vw,64px);margin-top:10px}
.band p{margin-top:14px;font-size:18px;opacity:.85;max-width:36em}
.layout{display:grid;grid-template-columns:290px minmax(0,1fr);gap:28px;align-items:start;margin-top:-64px;padding-bottom:80px;position:relative}
.side{position:sticky;top:20px;display:flex;flex-direction:column;gap:16px}
.box{background:#fff;border-radius:24px;box-shadow:0 20px 44px rgba(30,40,120,.12);padding:22px}
.box h3{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-bottom:10px}
.toc a{display:flex;gap:10px;align-items:baseline;padding:7px 10px;margin:0 -10px;border-radius:12px;text-decoration:none;color:#2A2E3D;font-size:15px;line-height:1.35}
.toc a b{font-weight:300;color:var(--accent);font-size:13px;min-width:20px}
.toc a:hover{background:var(--peri)}
.toc a.on{background:var(--peri);color:var(--accent);font-weight:600}
.box .updated{font-size:13px;color:var(--muted)}
.contact p{font-size:15px;color:#2A2E3D;margin-bottom:14px}
.contact .note{font-size:13px;color:var(--muted);margin:14px 0 0}
.button{display:inline-block;background:var(--coin);color:var(--ink);text-decoration:none;padding:11px 20px;border-radius:999px;font-weight:800;box-shadow:0 4px 0 var(--coin2);transition:transform .15s}
.button:hover{transform:translateY(-2px)}
.content{display:flex;flex-direction:column;gap:16px;min-width:0}
.callout{background:linear-gradient(135deg,#fff 0%,#F4F6FF 100%);border-radius:24px;padding:26px 28px;box-shadow:0 20px 44px rgba(30,40,120,.12);font-size:19px;line-height:1.55;border-left:6px solid var(--accent)}
.block{background:#fff;border-radius:24px;padding:28px clamp(22px,3vw,40px);box-shadow:0 10px 30px rgba(30,40,120,.07);scroll-margin-top:20px}
.block h2{display:flex;align-items:baseline;gap:14px;font-size:clamp(21px,2vw,25px);letter-spacing:-.02em;line-height:1.2;margin-bottom:10px}
.block h2 b{font-weight:200;font-size:1.5em;color:var(--accent);letter-spacing:-.04em;line-height:.8}
.block p{color:#2A2E3D;max-width:46em}
.block p+p{margin-top:12px}
.content a{color:var(--accent)}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.faq{background:#fff;border-radius:20px;box-shadow:0 10px 30px rgba(30,40,120,.07);padding:0 24px;transition:box-shadow .2s}
.faq[open]{box-shadow:0 20px 44px rgba(30,40,120,.13)}
.faq summary{cursor:pointer;font-weight:700;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:16px;padding:20px 0;font-size:17px}
.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:"+";flex:none;width:30px;height:30px;border-radius:50%;background:var(--peri);color:var(--accent);display:grid;place-items:center;font-size:20px;font-weight:500;transition:transform .2s}
.faq[open] summary:after{transform:rotate(45deg)}
.faq p{padding:0 0 22px;color:#2A2E3D;max-width:46em}
.content .m{display:none;font-size:13px;color:var(--muted);margin:8px 6px 0}
code{font-size:.9em}
@media (max-width:900px){
  .layout{grid-template-columns:1fr;margin-top:-56px}
  .side{position:static}
  .toc{display:none}
  .side.priv{display:none}
  .content .m{display:block}
  .band:after{width:84px;height:32px;bottom:auto;top:96px}
}
@media (prefers-color-scheme:dark){
  body.page{background:#070C26}
  .band{background:radial-gradient(120% 140% at 85% 0%,#2A4FB8 0%,#16297A 50%,var(--navy) 100%)}
  .box,.block,.faq{background:#121A44;box-shadow:none}
  .callout{background:linear-gradient(135deg,#17205A,#121A44);box-shadow:none;color:#fff}
  .toc a,.contact p,.block p,.faq p{color:#C9CEE3}
  .toc a:hover,.toc a.on{background:#1C2766}
  .toc a.on,.toc a b,.block h2 b,.content a{color:#9DB0FF}
  .box h3,.box .updated,.contact .note{color:#9AA2C2}
  .faq summary,.block h2,.block strong{color:#fff}
  .faq summary:after{background:#1C2766;color:#9DB0FF}
}
"""

PAGE_UI = {
    "es": {"toc": "En esta página", "privacy_sub": "Qué datos usa MyFinances y dónde se quedan.", "support_sub": "Escríbenos o busca tu respuesta aquí.", "contact": "Contacto"},
    "en": {"toc": "On this page", "privacy_sub": "What data MyFinances uses and where it stays.", "support_sub": "Write to us or find your answer here.", "contact": "Contact"},
    "pt": {"toc": "Nesta página", "privacy_sub": "Quais dados o MyFinances usa e onde eles ficam.", "support_sub": "Fale conosco ou encontre sua resposta aqui.", "contact": "Contato"},
}

SCROLLSPY = """<script>
(function(){var l=[].slice.call(document.querySelectorAll('.toc a'));if(!l.length||!('IntersectionObserver' in window))return;
var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){l.forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id)})}})},{rootMargin:'-20% 0px -70% 0px'});
l.forEach(function(a){var s=document.querySelector(a.getAttribute('href'));if(s)o.observe(s)})})();
</script>"""


def page(lang: str, key: str, body: str, title: str) -> str:
    here = PATHS[key][lang]
    ui, pui = UI[lang], PAGE_UI[lang]
    heading = re.search(r"<h1>(.*?)</h1>", body).group(1)
    body = re.sub(r"\s*<h1>.*?</h1>\s*", "", body, count=1)
    kicker = "" if heading == ui[key] else f'<div class="num">{ui[key]}</div>'
    script = ""
    if key == "privacy":
        lead = re.search(r'<p class="lead">(.*?)</p>', body, re.S).group(1)
        body = re.sub(r'\s*<p class="lead">.*?</p>', "", body, count=1, flags=re.S)
        chunks = re.split(r"<h2>(.*?)</h2>", body)[1:]
        blocks, toc = [], []
        for n, (h, content) in enumerate(zip(chunks[0::2], chunks[1::2]), 1):
            toc.append(f'<a href="#s{n}"><b>{n:02d}</b>{h}</a>')
            blocks.append(f'<section class="block" id="s{n}"><h2><b>{n:02d}</b>{h}</h2>{content.strip()}</section>')
        side = (f'<div class="box toc"><h3>{pui["toc"]}</h3>{"".join(toc)}</div>'
                f'<div class="box"><p class="updated">{ui["updated"]}: {UPDATED[lang]}</p></div>')
        main = f'<div class="callout">{lead}</div>' + "".join(blocks) + f'<p class="m">{ui["updated"]}: {UPDATED[lang]}</p>'
        sub = pui["privacy_sub"]
        script = SCROLLSPY
    else:
        lead = re.search(r'<p class="lead">(.*?)</p>', body, re.S).group(1)
        note = re.search(r'<p class="note">(.*?)</p>', body, re.S).group(1)
        body = re.sub(r'\s*<p class="(lead|note)">.*?</p>', "", body, flags=re.S)
        faq_h = re.search(r"<h2>(.*?)</h2>", body).group(1)
        items = re.findall(r"<details>.*?</details>", body, re.S)
        lead = lead.replace('<a class="button"', '</p><p><a class="button"')
        side = f'<div class="box contact"><h3>{pui["contact"]}</h3><p>{lead}</p><p class="note">{note}</p></div>'
        main = f'<h2 class="sr">{faq_h}</h2>' + "".join(i.replace("<details>", '<details class="faq">') for i in items)
        sub = pui["support_sub"]
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{ui['tagline']}">
<link rel="icon" href="{rel(here, 'icon.png')}">
<link rel="stylesheet" href="{rel(here, 'style.css')}">
</head>
<body class="page">
{topbar(lang, key)}
<div class="band"><div class="wide">{kicker}<h1>{heading}</h1><p>{sub}</p></div></div>
<div class="wide layout"><aside class="side{' priv' if key == 'privacy' else ''}">{side}</aside><main class="content">{main}</main></div>
{footer(lang, key)}
{script}
</body>
</html>
"""


def write(path: str, html: str) -> None:
    target = ROOT / path / "index.html" if path else ROOT / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")


for name, text in (("style.css", PAGE_CSS), ("home.css", HOME_CSS), ("home.js", HOME_JS)):
    (ROOT / name).write_text(text.strip() + "\n", encoding="utf-8")
for lang in ("es", "en", "pt"):
    write(PATHS["home"][lang], home(lang))
    write(PATHS["privacy"][lang], page(lang, "privacy", PRIVACY[lang], f"MyFinances · {UI[lang]['privacy']}"))
    write(PATHS["support"][lang], page(lang, "support", SUPPORT[lang], f"MyFinances · {UI[lang]['support']}"))
print("ok")
