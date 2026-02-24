<?php
// O Sistema A tenta falar com o SICC via Sidecar
$target = "http://sidecar:8001"; 

$start = microtime(true);
$opts = ["http" => ["timeout" => 30]];
$context = stream_context_create($opts);
$response = @file_get_contents($target, false, $context);
$end = microtime(true);
$duration = round($end - $start, 2);

if ($response === false) {
    header("HTTP/1.1 504 Gateway Timeout");
    echo "🛡️ ENVOY PROTEGEU O PHP: SICC demorou {$duration}s. Liberando thread.\n";
} else {
    echo "✅ SUCESSO: SICC respondeu em {$duration}s: $response\n";
}