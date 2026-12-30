import 'dart:convert';
import 'package:http/http.dart' as http;
import 'package:http_parser/http_parser.dart';
import 'package:image_picker/image_picker.dart';

class ApiService {
 // Android emulator -> 10.0.2.2; physical phone -> computer LAN IP.
 static const String baseUrl='http://10.0.2.2:8000';
 static Future<Map<String,dynamic>> health() async {
  final r=await http.get(Uri.parse('$baseUrl/health'));
  return jsonDecode(r.body) as Map<String,dynamic>;
 }
 static Future<Map<String,dynamic>> predictVideo(XFile file) async {
  final req=http.MultipartRequest('POST',Uri.parse('$baseUrl/api/v1/predict-video'));
  req.files.add(await http.MultipartFile.fromPath('file',file.path,contentType:MediaType('video','mp4')));
  final streamed=await req.send(); final body=await streamed.stream.bytesToString();
  if(streamed.statusCode>=400) throw Exception(body);
  return jsonDecode(body) as Map<String,dynamic>;
 }
 static Future<List<dynamic>> signs() async {
  final r=await http.get(Uri.parse('$baseUrl/api/v1/signs'));
  return jsonDecode(r.body) as List<dynamic>;
 }
}
