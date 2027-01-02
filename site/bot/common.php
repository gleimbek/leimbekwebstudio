<?php
// Funciones compartidas. No responde nada si se abre directamente.
if (basename($_SERVER['SCRIPT_FILENAME'] ?? '') === 'common.php') { http_response_code(404); exit; }

ini_set('display_errors', '0');
$cfg = require __DIR__ . '/config.php';
// Ajustes privados (como la clave de la IA), fuera de la web y del repositorio.
$private = dirname(rtrim($_SERVER['DOCUMENT_ROOT'], '/')) . '/leimbek-bot-datos/config.php';
if (@is_file($private)) $cfg = array_merge($cfg, require $private);
date_default_timezone_set($cfg['timezone']);

function out(array $data, int $code = 200): void {
    http_response_code($code);
    header('Content-Type: application/json; charset=utf-8');
    header('Cache-Control: no-store');
    echo json_encode($data, JSON_UNESCAPED_UNICODE);
    exit;
}

/** Solo acepta POST JSON enviados desde el mismo sitio. */
function read_request(): array {
    if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') out(['ok' => false, 'error' => 'method'], 405);
    $origin = parse_url($_SERVER['HTTP_ORIGIN'] ?? '', PHP_URL_HOST);
    $host = preg_replace('/:\d+$/', '', $_SERVER['HTTP_HOST'] ?? '');
    if (!$origin || strcasecmp($origin, $host) !== 0) out(['ok' => false, 'error' => 'origin'], 403);
    $raw = file_get_contents('php://input', false, null, 0, 40001);
    if (strlen($raw) > 40000) out(['ok' => false, 'error' => 'size'], 413);
    $in = json_decode($raw, true);
    if (!is_array($in)) out(['ok' => false, 'error' => 'json'], 400);
    return $in;
}

function text($v, int $max, bool $multiline = false): string {
    if (!is_string($v)) return '';
    $v = mb_scrub($v, 'UTF-8');
    $v = preg_replace($multiline ? '/[^\P{C}\n]/u' : '/\p{C}+/u', $multiline ? '' : ' ', $v);
    return mb_substr(trim($v), 0, $max);
}

/** Carpeta privada: fuera de la web si se puede; si no, dentro y bloqueada. */
function data_dir(array $cfg): ?string {
    $tries = $cfg['data_dir'] !== '' ? [$cfg['data_dir']]
        : [dirname(rtrim($_SERVER['DOCUMENT_ROOT'], '/')) . '/leimbek-bot-datos', __DIR__ . '/datos'];
    foreach ($tries as $d) {
        if ((@is_dir($d) || @mkdir($d, 0700, true)) && @is_writable($d)) {
            if (!file_exists("$d/.htaccess")) @file_put_contents("$d/.htaccess", "Require all denied\n");
            return $d;
        }
    }
    return null;
}

/** Cuenta usos por clave. Devuelve false si ya se llegó al límite. */
function allow(?string $dir, string $key, int $max, int $window): bool {
    if ($dir === null) return false;
    $f = @fopen("$dir/limites.json", 'c+');
    if (!$f) return false;
    flock($f, LOCK_EX);
    $all = json_decode(stream_get_contents($f), true) ?: [];
    $now = time();
    foreach ($all as $k => $r) if ($r[1] < $now) unset($all[$k]);
    $r = $all[$key] ?? [0, $now + $window];
    $ok = $r[0] < $max;
    if ($ok) $r[0]++;
    $all[$key] = $r;
    ftruncate($f, 0); rewind($f); fwrite($f, json_encode($all));
    flock($f, LOCK_UN); fclose($f);
    return $ok;
}

function visitor(): string {
    return substr(hash('sha256', date('Y-m-d') . ($_SERVER['REMOTE_ADDR'] ?? '')), 0, 16);
}

function log_error(?string $dir, string $msg): void {
    if ($dir) @file_put_contents("$dir/errores.log", date('c') . ' ' . $msg . "\n", FILE_APPEND | LOCK_EX);
}
