<?php
declare(strict_types=1);

namespace App\Service;

final class EmbeddingClient
{
    public function storeProductEmbedding(array $payload): array
    {
        $url = rtrim((string) (getenv('PYTHON_API_URL') ?: ''), '/');
        $endpoint = $url . '/embedding/producto';

        return $this->postJson($endpoint, $payload);
    }

    /**
     * @return array<int, array{id:int, score:float}>
     */
    public function searchQuestion(string $mensaje): array
    {
        $url = rtrim((string) (getenv('PYTHON_API_URL') ?: ''), '/');
        $endpoint = $url . '/embedding/pregunta';

        return $this->postJson($endpoint, ['mensaje' => $mensaje]);
    }

    /**
     * @return array<string, mixed>|array<int, array<string, mixed>>
     */
    private function postJson(string $url, array $payload): array
    {
        $body = json_encode($payload, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
        if ($body === false) {
            return ['ok' => false, 'error' => 'No se pudo codificar el payload'];
        }

        $context = stream_context_create([
            'http' => [
                'method' => 'POST',
                'header' => "Content-Type: application/json\r\n" .
                    "Accept: application/json\r\n",
                'content' => $body,
                'ignore_errors' => true,
                'timeout' => 15,
            ],
        ]);

        $response = file_get_contents($url, false, $context);
        if ($response === false) {
            return ['ok' => false, 'error' => 'No se pudo conectar con la API de Python'];
        }

        $decoded = json_decode($response, true);
        if (!is_array($decoded)) {
            return ['ok' => false, 'error' => 'Respuesta inválida desde la API de Python'];
        }

        return $decoded;
    }
}