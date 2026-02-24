<?php
// sistema_b.php simula lentidao e falhas do SICC
$delay = (rand(1, 10) <= 9) ? 1 : 12; // 90% chance de ser rápido (1s), 10% de falhar (12s)
sleep($delay);
echo "Sucesso SICC";