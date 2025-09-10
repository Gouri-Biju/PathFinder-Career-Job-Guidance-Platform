import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'dart:convert';
import 'package:shared_preferences/shared_preferences.dart';

// You might also want to add a page for booking an appointment,
// or viewing consultation history, similar to how we added "Equipments" for the instructor.
// import 'book_appointment_page.dart';

class ViewPhysicianPage extends StatefulWidget {
  const ViewPhysicianPage({super.key});

  @override
  State<ViewPhysicianPage> createState() => _ViewPhysicianPageState();
}

class _ViewPhysicianPageState extends State<ViewPhysicianPage> {
  Map<String, dynamic>? physician;
  bool _isLoading = true;
  String baseUrl = "";

  @override
  void initState() {
    super.initState();
    _fetchPhysician();
  }

  Future<void> _fetchPhysician() async {
    SharedPreferences prefs = await SharedPreferences.getInstance();
    baseUrl = prefs.getString('url') ?? '';
    String memberId = prefs.getString('lid') ?? '';

    if (baseUrl.isEmpty) {
      _showSnackBar("Server URL not set. Please configure in settings.", Colors.red);
      setState(() => _isLoading = false);
      return;
    }

    if (memberId.isEmpty) {
      _showSnackBar("Member ID not found. Please log in again.", Colors.red);
      setState(() => _isLoading = false);
      return;
    }

    try {
      final response = await http.post(
        Uri.parse("$baseUrl/api/view_physician"),
        body: {'login_id': memberId},
      );

      if (response.statusCode == 200) {
        final data = json.decode(response.body);
        if (data['status'] == 'success' && data['data'] != null) {
          setState(() {
            physician = data['data'];
          });
        } else {
          _showSnackBar("No physician assigned to you.", Colors.orange);
        }
      } else {
        _showSnackBar("Failed to load physician data. Status: ${response.statusCode}", Colors.red);
      }
    } catch (e) {
      _showSnackBar("Error fetching physician: $e", Colors.red);
    } finally {
      setState(() {
        _isLoading = false;
      });
    }
  }

  void _showSnackBar(String message, Color color) {
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(content: Text(message), backgroundColor: color),
    );
  }

  void _navigateToBookAppointment() {
    // Replace with your actual navigation
    // Navigator.push(
    //   context,
    //   MaterialPageRoute(builder: (context) => const BookAppointmentPage()),
    // );
    _showSnackBar("Booking an appointment (feature coming soon!).", Colors.blueAccent);
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text(
          "Your Healthcare Partner", // More empathetic title
          style: TextStyle(color: Colors.white, fontWeight: FontWeight.bold),
        ),
        backgroundColor: Colors.blue.shade700, // Deeper blue for app bar
        iconTheme: const IconThemeData(color: Colors.white),
        actions: [
          IconButton(
            icon: const Icon(Icons.event_note, color: Colors.white), // Icon for appointment booking
            tooltip: 'Book Appointment',
            onPressed: _navigateToBookAppointment,
          ),
          const SizedBox(width: 8),
        ],
      ),
      body: _isLoading
          ? const Center(child: CircularProgressIndicator(color: Colors.blue))
          : physician == null
          ? const Center(
        child: Padding(
          padding: EdgeInsets.all(20.0),
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              Icon(Icons.person_off, size: 60, color: Colors.grey),
              SizedBox(height: 10),
              Text(
                "No physician details available.",
                textAlign: TextAlign.center,
                style: TextStyle(fontSize: 18, color: Colors.grey),
              ),
            ],
          ),
        ),
      )
          : SingleChildScrollView(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start, // Align content to start
          children: [
            // Physician Profile Section (Image & Name)
            Center(
              child: Column(
                children: [
                  CircleAvatar(
                    backgroundImage: (physician!['image'] != null && physician!['image'].isNotEmpty)
                        ? NetworkImage("$baseUrl/static/media/${physician!['image']}")
                        : const AssetImage('assets/placeholder_doctor.png') as ImageProvider,
                    radius: 70, // Slightly larger avatar
                    backgroundColor: Colors.blue.shade100,
                  ),
                  const SizedBox(height: 20),
                  Text(
                    "${physician!['physician_name'] ?? 'N/A'}",
                    style: TextStyle(
                      fontSize: 28, // Larger name
                      fontWeight: FontWeight.bold,
                      color: Colors.blue.shade900, // Darker blue for name
                    ),
                  ),
                  Text(
                    "Your Health & Wellness Partner", // New descriptive text
                    style: TextStyle(
                      fontSize: 16,
                      color: Colors.grey.shade600,
                      fontStyle: FontStyle.italic,
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 30),

            // Qualification & Contact Info Section
            _buildSectionTitle("Contact & Credentials"),
            Card(
              elevation: 6,
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(15),
              ),
              margin: const EdgeInsets.only(bottom: 20),
              child: Padding(
                padding: const EdgeInsets.all(20.0),
                child: Column(
                  children: [
                    _buildInfoRow(Icons.medical_services, "Qualification", "${physician!['qualification'] ?? 'N/A'}"),
                    const Divider(height: 20, thickness: 1, color: Colors.blueGrey), // Divider for visual separation
                    _buildInfoRow(Icons.phone, "Phone", "${physician!['phone_number'] ?? 'N/A'}"),
                    _buildInfoRow(Icons.email, "Email", "${physician!['email'] ?? 'N/A'}"),
                    // You might add an address or clinic hours here
                    // _buildInfoRow(Icons.location_on, "Clinic Address", "${physician!['address'] ?? 'N/A'}"),
                  ],
                ),
              ),
            ),
            // Quick Actions Section (e.g., Book Appointment)
            _buildSectionTitle("Quick Actions"),
            Row(
              children: [
                _buildActionButton(
                  context,
                  icon: Icons.calendar_today,
                  label: "Book Appointment",
                  onPressed: _navigateToBookAppointment,
                ),
                // You can add more buttons here, e.g., "View Consultation History"
                // _buildActionButton(
                //   context,
                //   icon: Icons.history,
                //   label: "Consult History",
                //   onPressed: () {
                //     _showSnackBar("View consultation history (feature coming soon!).", Colors.grey);
                //   },
                // ),
              ],
            ),
          ],
        ),
      ),
    );
  }

  // Helper widget for section titles
  Widget _buildSectionTitle(String title) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 15.0, top: 10.0),
      child: Text(
        title,
        style: TextStyle(
          fontSize: 20,
          fontWeight: FontWeight.bold,
          color: Colors.blue.shade800,
        ),
      ),
    );
  }

  // Helper widget for information rows
  Widget _buildInfoRow(IconData icon, String label, String value) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 8.0),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Icon(icon, color: Colors.blue.shade400, size: 24),
          const SizedBox(width: 15),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  label,
                  style: const TextStyle(
                    fontSize: 14,
                    color: Colors.grey,
                  ),
                ),
                Text(
                  value,
                  style: const TextStyle(
                    fontSize: 18,
                    fontWeight: FontWeight.w600,
                    color: Colors.black87,
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }

  // Helper widget for action buttons (reused from previous example, adapted color)
  Widget _buildActionButton(BuildContext context, {required IconData icon, required String label, required VoidCallback onPressed}) {
    return Expanded(
      child: Padding(
        padding: const EdgeInsets.symmetric(horizontal: 8.0),
        child: ElevatedButton.icon(
          onPressed: onPressed,
          icon: Icon(icon, color: Colors.white),
          label: Text(label, style: const TextStyle(color: Colors.white)),
          style: ElevatedButton.styleFrom(
            backgroundColor: Colors.blue.shade600, // Button background
            shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(10),
            ),
            padding: const EdgeInsets.symmetric(vertical: 12),
          ),
        ),
      ),
    );
  }
}