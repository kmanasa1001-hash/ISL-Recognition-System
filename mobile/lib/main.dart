import 'package:flutter/material.dart';
import 'screens/home_screen.dart';
void main()=>runApp(const IslApp());
class IslApp extends StatelessWidget {
 const IslApp({super.key});
 @override Widget build(BuildContext context)=>MaterialApp(
  debugShowCheckedModeBanner:false,title:'ISL Connect',
  theme:ThemeData(colorScheme:ColorScheme.fromSeed(seedColor:const Color(0xff5558d7)),useMaterial3:true),
  home:const HomeScreen());
}
