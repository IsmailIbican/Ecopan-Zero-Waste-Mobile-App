import 'package:flutter/material.dart';
import '../models/ingredient_model.dart';

class IngredientCard extends StatelessWidget {
  final Ingredients ingredient;

  const IngredientCard({super.key, required this.ingredient});

  @override
  Widget build(BuildContext context) {
    final daysLeft = ingredient.expirationDate
        .difference(DateTime.now())
        .inDays;

    Color statusColor = Colors.green;
    String statusText = '$daysLeft days left!';

    if (daysLeft <= 0) {
      statusColor = Colors.red;
      statusText = 'Expired!';
    } else if (daysLeft <= 3) {
      statusColor = Colors.redAccent;
      statusText = 'Expiring soon!';
    } else if (daysLeft <= 7) {
      statusColor = Colors.orange;
      statusText = 'Expiring in a week!';
    }

    return Container(
      margin: const EdgeInsets.only(bottom: 16),
      padding: const EdgeInsets.all(12),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(24),
        boxShadow: [
          BoxShadow(
            color: Colors.black.withValues(alpha: 0.4),
            blurRadius: 10,
            offset: const Offset(0, 4),
          ),
        ],
      ),
      child: Row(
        children: [
          Container(
            width: 80,
            height: 80,
            decoration: BoxDecoration(
              borderRadius: BorderRadius.circular(16),
              color: Colors.grey.shade100,
              image: ingredient.imageUrl != null
                  ? DecorationImage(
                      image: NetworkImage(ingredient.imageUrl!),
                      fit: BoxFit.cover,
                    )
                  : null,
            ),
            child: ingredient.imageUrl == null
                ? const Icon(Icons.fastfood, size: 40, color: Colors.grey)
                : null,
          ),
          const SizedBox(width: 16),

          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  ingredient.name,
                  style: const TextStyle(
                    fontSize: 16,
                    fontWeight: FontWeight.bold,
                    color: Colors.black87,
                  ),
                  overflow: TextOverflow.ellipsis,
                ),
                const SizedBox(height: 8),
                Row(
                  children: [
                    Icon(Icons.calendar_today, size: 14, color: statusColor),
                    const SizedBox(width: 4),
                    Text(
                      statusText,
                      style: TextStyle(
                        fontSize: 12,
                        color: statusColor,
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                    const Spacer(),
                    Icon(Icons.more_horiz, color: Colors.grey.shade400),
                  ],
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
