import 'package:flutter/material.dart';
import 'package:image_picker/image_picker.dart';
import '../services/api_service.dart';

class HomeScreen extends StatefulWidget { const HomeScreen({super.key}); @override State<HomeScreen> createState()=>_HomeScreenState(); }
class _HomeScreenState extends State<HomeScreen>{
 String output='No translation yet'; String status='Ready'; bool busy=false; List<dynamic> signs=[];
 @override void initState(){super.initState();ApiService.signs().then((v){if(mounted)setState(()=>signs=v);}).catchError((_){ });}
 Future<void> upload({ImageSource source=ImageSource.gallery}) async {
  final picker=ImagePicker(); final file=await picker.pickVideo(source:source);
  if(file==null)return; setState(()=>busy=true);
  try{final r=await ApiService.predictVideo(file);setState(()=>output=(r['label']??r['message']??'No result').toString());}
  catch(e){setState(()=>status='API error: $e');}
  finally{if(mounted)setState(()=>busy=false);}
 }
 @override Widget build(BuildContext context)=>Scaffold(
  appBar:AppBar(title:const Text('ISL Connect'),subtitle:const Text('AI Sign Language Translator')),
  body:ListView(padding:const EdgeInsets.all(20),children:[
   Container(padding:const EdgeInsets.all(22),decoration:BoxDecoration(color:const Color(0xff202b5a),borderRadius:BorderRadius.circular(20)),child:const Column(crossAxisAlignment:CrossAxisAlignment.start,children:[Text('Every gesture has a voice.',style:TextStyle(color:Colors.white,fontSize:26,fontWeight:FontWeight.bold)),SizedBox(height:8),Text('Indian Sign Language translation',style:TextStyle(color:Colors.white70))])),
   const SizedBox(height:20),
   Card(child:Padding(padding:const EdgeInsets.all(18),child:Column(crossAxisAlignment:CrossAxisAlignment.start,children:[
    const Text('Translate a video',style:TextStyle(fontSize:19,fontWeight:FontWeight.bold)),
    const SizedBox(height:10),
    Wrap(spacing:10,runSpacing:8,children:[
     FilledButton.icon(onPressed:busy?null:()=>upload(source:ImageSource.camera),icon:const Icon(Icons.videocam),label:const Text('Record sign')),
     OutlinedButton.icon(onPressed:busy?null:()=>upload(source:ImageSource.gallery),icon:const Icon(Icons.video_library),label:const Text('Choose video'))
    ]),
    const SizedBox(height:12),Text('Result: $output'),Text(status,style:Theme.of(context).textTheme.bodySmall)
   ]))),
   const SizedBox(height:16),const Text('Text to sign dictionary',style:TextStyle(fontSize:19,fontWeight:FontWeight.bold)),
   const SizedBox(height:8),...signs.map((s)=>Card(child:ListTile(leading:const Icon(Icons.sign_language),title:Text(s['english']??s['gloss']),subtitle:Text(s['description']??''))))
  ]));
}
