import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/ingredient_model.dart';

class ApiService {
  static const String baseUrl = "http://10.0.2.2:8000/api";

  static Future<bool> addManualProduct({
    required String name,
    required DateTime expirationDate,
    required double quantity,
    required String unit,
    String? barcode,
  }) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/inventory/add'),
        headers: {"Content-Type": "application/json"},
        body: json.encode({
          "name": name,
          "quantity": quantity,
          "unit": unit,
          "barcode": barcode ?? "",
          "expiration_date":
              "${expirationDate.year}-${expirationDate.month.toString().padLeft(2, '0')}-${expirationDate.day.toString().padLeft(2, '0')}",
          "image_url": "https://www.themealdb.com/images/ingredients/$name.png",
        }),
      );

      return response.statusCode == 200 || response.statusCode == 201;
    } catch (e) {
      print("API Hatası (addManualProduct): $e");
      return false;
    }
  }

  static Future<List<Ingredients>> fetchInventory() async {
    try {
      final response = await http.get(Uri.parse('$baseUrl/inventory/'));

      if (response.statusCode == 200) {
        List<dynamic> data = json.decode(utf8.decode(response.bodyBytes));
        return data
            .map(
              (json) => Ingredients(
                id: json['id'],
                name: json['name'],
                quantity: json['quantity'].toDouble(),
                unit: json['unit'],
                barcode: json['barcode'],
                expirationDate: DateTime.parse(json['expiration_date']),
                imageUrl: json['image_url'],
              ),
            )
            .toList();
      } else {
        print("Envanter çekilemedi. Hata Kodu: ${response.statusCode}");
        return [];
      }
    } catch (e) {
      print("API Hatası (fetchInventory): $e");
      return [];
    }
  }

  static Future<Ingredients?> scanBarcode(
    String barcode,
    DateTime expDate,
  ) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/inventory/scan'),
        headers: {"Content-Type": "application/json"},
        body: json.encode({
          "barcode": barcode,
          "expiration_date":
              "${expDate.year}-${expDate.month.toString().padLeft(2, '0')}-${expDate.day.toString().padLeft(2, '0')}",
        }),
      );

      if (response.statusCode == 200 || response.statusCode == 201) {
        final data = json.decode(utf8.decode(response.bodyBytes));
        return Ingredients(
          id: data['id'],
          name: data['name'],
          quantity: data['quantity'].toDouble(),
          unit: data['unit'],
          barcode: data['barcode'],
          expirationDate: DateTime.parse(data['expiration_date']),
          imageUrl: data['image_url'],
        );
      }
      return null;
    } catch (e) {
      print("API Hatası (scanBarcode): $e");
      return null;
    }
  }

  static Future<String?> sendChatMessageToGemini(String message) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/recipes/chat'),
        headers: {"Content-Type": "application/json"},
        body: json.encode({"message": message}),
      );

      if (response.statusCode == 200) {
        final data = json.decode(utf8.decode(response.bodyBytes));
        return data['reply'];
      } else {
        print("Gemini Sohbet Hatası Kodu: ${response.statusCode}");
        return null;
      }
    } catch (e) {
      print("API Hatası (sendChatMessageToGemini): $e");
      return null;
    }
  }

  static Future<bool> deleteProduct(int id) async {
    try {
      final response = await http.delete(Uri.parse('$baseUrl/inventory/$id'));

      return response.statusCode == 200;
    } catch (e) {
      print("API Hatası (deleteProduct): $e");
      return false;
    }
  }
}
