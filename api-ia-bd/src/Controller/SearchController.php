<?php
declare(strict_types=1);

namespace App\Controller;

use App\Repository\ProductoMockup;
use App\Service\EmbeddingClient;

final class SearchController
{
    public function __construct(
        private ProductoMockup $products,
        private EmbeddingClient $embeddings
    ) {
    }

    public function storeProductEmbedding(): array
    {
        $results = [];

        foreach ($this->products->findAll() as $product) {
            $results[] = $this->embeddings->storeProductEmbedding($product);
        }

        return [
            'ok' => true,
            'total' => count($results),
            'results' => $results,
        ];
    }

    public function search(array $input): array
    {
        $mensaje = (string) ($input['mensaje'] ?? '');
        $matches = $this->embeddings->searchQuestion($mensaje);
        if (!array_is_list($matches)) {
            return $matches;
        }

        $ids = array_map(static fn(array $match): int => (int) $match['id'], $matches);

        return [
            'mensaje' => $mensaje,
            'matches' => $matches,
            'products' => $this->products->findByIds($ids),
        ];
    }
}