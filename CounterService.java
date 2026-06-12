import com.sun.net.httpserver.*;
import java.io.*;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;
import org.json.simple.JSONArray;
import org.json.simple.JSONObject;
import org.json.simple.parser.JSONParser;

public class CounterService {
    private static final int PORT = 8080;
    private static final ConcurrentHashMap<String, Counter> counters = new ConcurrentHashMap<>();
    private static final JSONParser parser = new JSONParser();
    
    static class Counter {
        String id;
        String name;
        long value;
        long step;
        
        Counter(String id, String name, long step) {
            this.id = id;
            this.name = name;
            this.value = 0;
            this.step = step;
        }
        
        JSONObject toJSON() {
            JSONObject obj = new JSONObject();
            obj.put("id", id);
            obj.put("name", name);
            obj.put("value", value);
            obj.put("step", step);
            return obj;
        }
    }
    
    public static void main(String[] args) throws IOException {
        HttpServer server = HttpServer.create(new InetSocketAddress("localhost", PORT), 0);
        
        // GET /counters - Get all counters
        server.createContext("/counters", exchange -> {
            if ("GET".equals(exchange.getRequestMethod())) {
                JSONArray arr = new JSONArray();
                counters.values().forEach(c -> arr.add(c.toJSON()));
                sendResponse(exchange, 200, arr.toJSONString());
            } else if ("POST".equals(exchange.getRequestMethod())) {
                String body = readBody(exchange);
                try {
                    JSONObject obj = (JSONObject) parser.parse(body);
                    String id = UUID.randomUUID().toString();
                    String name = (String) obj.get("name");
                    long step = ((Number) obj.getOrDefault("step", 1L)).longValue();
                    
                    Counter counter = new Counter(id, name, step);
                    counters.put(id, counter);
                    
                    sendResponse(exchange, 201, counter.toJSON().toJSONString());
                } catch (Exception e) {
                    sendResponse(exchange, 400, "{\"error\":\"" + e.getMessage() + "\"}");
                }
            } else {
                sendResponse(exchange, 405, "{\"error\":\"Method not allowed\"}");
            }
        });
        
        // POST /counters/{id}/increment
        server.createContext("/counters/", exchange -> {
            String path = exchange.getRequestURI().getPath();
            String[] parts = path.split("/");
            
            if (parts.length < 4) {
                sendResponse(exchange, 404, "{\"error\":\"Not found\"}");
                return;
            }
            
            String counterId = parts[2];
            String action = parts[3];
            Counter counter = counters.get(counterId);
            
            if (counter == null) {
                sendResponse(exchange, 404, "{\"error\":\"Counter not found\"}");
                return;
            }
            
            if ("increment".equals(action) && "POST".equals(exchange.getRequestMethod())) {
                counter.value += counter.step;
                sendResponse(exchange, 200, counter.toJSON().toJSONString());
            } else if ("decrement".equals(action) && "POST".equals(exchange.getRequestMethod())) {
                counter.value -= counter.step;
                sendResponse(exchange, 200, counter.toJSON().toJSONString());
            } else if ("reset".equals(action) && "POST".equals(exchange.getRequestMethod())) {
                counter.value = 0;
                sendResponse(exchange, 200, counter.toJSON().toJSONString());
            } else if ("DELETE".equals(exchange.getRequestMethod())) {
                counters.remove(counterId);
                sendResponse(exchange, 200, "{\"message\":\"Deleted\"}");
            } else {
                sendResponse(exchange, 405, "{\"error\":\"Method not allowed\"}");
            }
        });
        
        server.setExecutor(null);
        server.start();
        System.out.println("Counter Service running on http://localhost:" + PORT);
    }
    
    private static void sendResponse(HttpExchange exchange, int code, String response) throws IOException {
        byte[] bytes = response.getBytes(StandardCharsets.UTF_8);
        exchange.getResponseHeaders().add("Content-Type", "application/json");
        exchange.getResponseHeaders().add("Access-Control-Allow-Origin", "*");
        exchange.getResponseHeaders().add("Access-Control-Allow-Methods", "GET, POST, DELETE, OPTIONS");
        exchange.getResponseHeaders().add("Access-Control-Allow-Headers", "Content-Type");
        
        if ("OPTIONS".equals(exchange.getRequestMethod())) {
            exchange.sendResponseHeaders(200, 0);
            exchange.close();
        } else {
            exchange.sendResponseHeaders(code, bytes.length);
            exchange.getResponseBody().write(bytes);
            exchange.close();
        }
    }
    
    private static String readBody(HttpExchange exchange) throws IOException {
        InputStream is = exchange.getRequestBody();
        ByteArrayOutputStream result = new ByteArrayOutputStream();
        byte[] buffer = new byte[1024];
        int length;
        while ((length = is.read(buffer)) != -1) {
            result.write(buffer, 0, length);
        }
        return result.toString(StandardCharsets.UTF_8);
    }
}
