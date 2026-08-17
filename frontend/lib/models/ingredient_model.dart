class Ingredients {
  final int id;
  final String name;
  final double? quantity;
  final String? unit;
  final String? barcode;
  final DateTime expirationDate;
  final String? imageUrl;

  Ingredients({
    required this.id,
    required this.name,
    this.quantity,
    this.unit,
    this.barcode,
    required this.expirationDate,
    this.imageUrl,
  });

  factory Ingredients.fromJson(Map<String, dynamic> json) {
    return Ingredients(
      id: json['id'],
      name: json['name'],
      barcode: json['barcode'],
      expirationDate: DateTime.parse(json['expiration_date']),
      imageUrl: json['image_url'],
    );
  }
}
