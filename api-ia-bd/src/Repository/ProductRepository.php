<?php
declare(strict_types=1);

namespace App\Repository;

final class ProductRepository
{
    /**
     * @param array<int> $ids
     * @return array<int, array<string, mixed>>
     */
    public function findByIds(array $ids): array
    {
        $products = [];

        foreach ($ids as $id) {
            $products[] = [
                'id' => $id,
                'nombre' => 'Producto de ejemplo ' . $id,
                'categoria' => 'Sin conectar',
            ];
        }

        return $products;
    }
}