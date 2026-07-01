<?php
declare(strict_types=1);

require_once __DIR__ . '/../src/Repository/ProductoMockup.php';

use App\Repository\ProductoMockup;

$repository = new ProductoMockup();
$product = $repository->findById(15);

if ($product === null || $product['nombre'] !== 'Taladro Bosch GSB 18V') {
    fwrite(STDERR, "Smoke test failed\n");
    exit(1);
}

echo "Smoke test passed\n";