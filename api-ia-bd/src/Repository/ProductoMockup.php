<?php
declare(strict_types=1);

namespace App\Repository;

final class ProductoMockup
{
    /**
     * @return array<int, array<string, mixed>>
     */
    public function findAll(): array
    {
        return [
            [
                'id' => 15,
                'nombre' => 'Taladro Bosch GSB 18V',
                'categoria' => 'Herramientas',
                'descripcion' => 'Taladro percutor inalámbrico para hormigón',
            ],
            [
                'id' => 27,
                'nombre' => 'Amoladora Makita',
                'categoria' => 'Herramientas',
                'descripcion' => 'Amoladora angular para corte y desbaste',
            ],
        ];
    }

    /**
     * @return array<int, array<string, mixed>>
     */
    public function findByIds(array $ids): array
    {
        $products = [];

        foreach ($ids as $id) {
            $product = $this->findById($id);
            if ($product !== null) {
                $products[] = $product;
            }
        }

        return $products;
    }

    /**
     * @return array<string, mixed>|null
     */
    public function findById(int $id): ?array
    {
        foreach ($this->findAll() as $product) {
            if ((int) $product['id'] === $id) {
                return $product;
            }
        }

        return null;
    }
}