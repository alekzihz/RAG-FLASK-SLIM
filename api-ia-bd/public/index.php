<?php
declare(strict_types=1);

require __DIR__ . '/../vendor/autoload.php';

use App\Controller\SearchController;
use App\Repository\ProductoMockup;
use App\Service\EmbeddingClient;
use Slim\Factory\AppFactory;

$app = AppFactory::create();
$app->addBodyParsingMiddleware();

$controller = new SearchController(
    new ProductoMockup(),
    new EmbeddingClient()
);

$app->get('/health', function ($request, $response) {
    $response->getBody()->write(json_encode(['ok' => true], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES));
    return $response->withHeader('Content-Type', 'application/json; charset=utf-8');
});

$app->post('/embedding/producto', function ($request, $response) use ($controller) {
    $result = $controller->storeProductEmbedding();
    $response->getBody()->write(json_encode($result, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES));
    return $response->withHeader('Content-Type', 'application/json; charset=utf-8');
});

$app->post('/embedding/pregunta', function ($request, $response) use ($controller) {
    $payload = (array) $request->getParsedBody();
    $result = $controller->search($payload);
    $response->getBody()->write(json_encode($result, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES));
    return $response->withHeader('Content-Type', 'application/json; charset=utf-8');
});

$app->run();