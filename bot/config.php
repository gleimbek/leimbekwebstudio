<?php
// Configuración del bot. Este archivo no se puede leer desde el navegador.
return [
    // A dónde llega el aviso de cada cliente nuevo.
    'lead_email' => 'contact@leimbekwebstudio.com',
    // Remitente del aviso. Debe ser un correo real de su dominio.
    'from_email' => 'contact@leimbekwebstudio.com',

    // Opcional: clave de la API de Claude (platform.claude.com).
    // No la escribas aquí si este archivo está en GitHub: crea leimbek-bot-datos/config.php,
    // un nivel arriba de public_html, con: <?php return ['claude_api_key' => '...'];
    // Vacía = el bot responde solo con kb.json. Con clave = entiende preguntas libres.
    'claude_api_key' => '',
    'claude_model'   => 'claude-haiku-5-5',

    // Límites para evitar abuso y gasto inesperado.
    'ai_per_visitor_hour' => 30,
    'ai_per_day'          => 300,
    'leads_per_visitor_hour' => 6,

    // Carpeta donde se guarda clientes.csv. Vacía = fuera de la carpeta pública.
    'data_dir' => '',
    'timezone' => 'America/Los_Angeles',
];
