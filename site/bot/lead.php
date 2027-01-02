<?php
// Recibe nombre, email y WhatsApp: los guarda en clientes.csv y avisa por correo.
require __DIR__ . '/common.php';
$in = read_request();
if (text($in['website'] ?? '', 50) !== '') out(['ok' => true]); // trampa para robots

$name  = text($in['name'] ?? '', 80);
$email = text($in['email'] ?? '', 120);
$phone = preg_replace('/\D/', '', text($in['phone'] ?? '', 30));
$bad = [];
if (mb_strlen($name) < 2) $bad[] = 'name';
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) $bad[] = 'email';
if (strlen($phone) < 8 || strlen($phone) > 15) $bad[] = 'phone';
if ($bad) out(['ok' => false, 'fields' => $bad], 422);

$lang = ($in['lang'] ?? '') === 'es' ? 'es' : 'en';
$page = text($in['page'] ?? '', 200);
$chat = text($in['chat'] ?? '', 5000, true);
// Respuestas de la encuesta de propuesta (vacías si solo pidió hablar con alguien).
$p = is_array($in['project'] ?? null) ? $in['project'] : [];
$type = text($p['type'] ?? '', 80);
$biz = text($p['biz'] ?? '', 120);
$budget = text($p['budget'] ?? '', 80);
$need = text($p['need'] ?? '', 1000, true);

$dir = data_dir($cfg);
if ($dir !== null && !allow($dir, 'lead:' . visitor(), $cfg['leads_per_visitor_hour'], 3600)) out(['ok' => false, 'error' => 'limit'], 429);

// Evita que una celda se ejecute como fórmula al abrir el CSV en Excel.
$cell = fn(string $s): string => preg_match('/^[=+\-@\t\r]/', $s) ? "'" . $s : $s;

$saved = false;
if ($dir !== null && ($f = @fopen("$dir/clientes.csv", 'a'))) {
    flock($f, LOCK_EX);
    if (fstat($f)['size'] === 0) {
        fwrite($f, "\xEF\xBB\xBF");
        fputcsv($f, ['Fecha', 'Nombre', 'Email', 'WhatsApp', 'Negocio', 'Proyecto', 'Presupuesto', 'Qué necesita', 'Idioma', 'Página', 'Conversación'], ',', '"', '');
    }
    $saved = fputcsv($f, array_map($cell, [date('Y-m-d H:i'), $name, $email, "https://wa.me/$phone", $biz, $type, $budget, $need, $lang, $page, $chat]), ',', '"', '') !== false;
    flock($f, LOCK_UN); fclose($f);
}

$body = "Nuevo cliente desde el bot del sitio\n\nNombre: $name\nEmail: $email\nWhatsApp: +$phone\nAbrir chat: https://wa.me/$phone\n"
      . ($type !== '' ? "\nPROPUESTA\nNegocio: " . ($biz ?: '(no lo dio)') . "\nProyecto: $type\nPresupuesto: $budget\nQué necesita: $need\n\n" : '')
      . "Idioma: " . ($lang === 'es' ? 'español' : 'inglés') . "\nPágina: $page\n\nConversación:\n$chat\n";
$mailed = @mail(
    $cfg['lead_email'],
    mb_encode_mimeheader(($type !== '' ? "Propuesta para " : "Nuevo cliente: ") . $name, 'UTF-8'),
    $body,
    ['From' => 'Bot Leimbek <' . $cfg['from_email'] . '>', 'Reply-To' => $email,
     'Content-Type' => 'text/plain; charset=UTF-8', 'Content-Transfer-Encoding' => '8bit']
);
if (!$saved) log_error($dir, 'No se pudo guardar clientes.csv');
if (!$mailed) log_error($dir, 'No se pudo enviar el correo de aviso');
out(['ok' => $saved || $mailed], $saved || $mailed ? 200 : 500);
