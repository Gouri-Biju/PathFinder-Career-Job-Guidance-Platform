import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter_code/userhome.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:http/http.dart' as http;
void main() {
  runApp(const loginApp());
}

class loginApp extends StatelessWidget {
  const loginApp({super.key});

  // This widget is the root of your application.
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Flutter Demo',
      theme: ThemeData(
        // This is the theme of your application.
        //
        // TRY THIS: Try running your application with "flutter run". You'll see
        // the application has a purple toolbar. Then, without quitting the app,
        // try changing the seedColor in the colorScheme below to Colors.green
        // and then invoke "hot reload" (save your changes or press the "hot
        // reload" button in a Flutter-supported IDE, or press "r" if you used
        // the command line to start the app).
        //
        // Notice that the counter didn't reset back to zero; the application
        // state is not lost during the reload. To reset the state, use hot
        // restart instead.
        //
        // This works for code too, not just values: Most code changes can be
        // tested with just a hot reload.
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.deepPurple),
      ),
      home: const loginPage(title: 'Flutter Demo Home Page'),
    );
  }
}

class loginPage extends StatefulWidget {
  const loginPage({super.key, required this.title});

  // This widget is the home page of your application. It is stateful, meaning
  // that it has a State object (defined below) that contains fields that affect
  // how it looks.

  // This class is the configuration for the state. It holds the values (in this
  // case the title) provided by the parent (in this case the App widget) and
  // used by the build method of the State. Fields in a Widget subclass are
  // always marked "final".

  final String title;

  @override
  State<loginPage> createState() => _loginPageState();
}

class _loginPageState extends State<loginPage> {
  final _logKey = GlobalKey<FormState>();
  TextEditingController _uname = new TextEditingController();
  TextEditingController _pwd = new TextEditingController();
  @override
  Widget build(BuildContext context) {
    // This method is rerun every time setState is called, for instance as done
    // by the _incrementCounter method above.
    //
    // The Flutter framework has been optimized to make rerunning build methods
    // fast, so that you can just rebuild anything that needs updating rather
    // than having to individually change instances of widgets.
    return Scaffold(
      appBar: AppBar(
        // TRY THIS: Try changing the color here to a specific color (to
        // Colors.amber, perhaps?) and trigger a hot reload to see the AppBar
        // change color while the other colors stay the same.
        backgroundColor: Theme.of(context).colorScheme.inversePrimary,
        // Here we take the value from the loginPage object that was created by
        // the App.build method, and use it to set our appbar title.
        title: Text(widget.title),
      ),
      body: Center(
        // Center is a layout widget. It takes a single child and positions it
        // in the middle of the parent.
        child: Column(
          // Column is also a layout widget. It takes a list of children and
          // arranges them vertically. By default, it sizes itself to fit its
          // children horizontally, and tries to be as tall as its parent.
          //
          // Column has various properties to control how it sizes itself and
          // how it positions its children. Here we use mainAxisAlignment to
          // center the children vertically; the main axis here is the vertical
          // axis because Columns are vertical (the cross axis would be
          // horizontal).
          //
          // TRY THIS: Invoke "debug painting" (choose the "Toggle Debug Paint"
          // action in the IDE, or press "p" in the console), to see the
          // wireframe for each widget.
          mainAxisAlignment: MainAxisAlignment.center,
          children: <Widget>[
            Text('Login'),
            Form(
              key: _logKey,
              child: Column(
                children: [
                  TextFormField(
                    controller: _uname,
                    decoration: InputDecoration(
                      border: OutlineInputBorder(),
                      label: Text('Username'),
                    ),
                    validator: (value) {
                      if (value!.isEmpty) {
                        return 'Enter username';
                      }
                      return null;
                    },
                  ),
                  TextFormField(
                    controller: _pwd,
                    decoration: InputDecoration(
                      border: OutlineInputBorder(),
                      label: Text('Password'),
                    ),
                  ),
                  SizedBox(height: 10),
                  ElevatedButton(
                    onPressed: () async {
                      if (_logKey.currentState!.validate()) {
                        String uname = _uname.text.trim();
                        String pwd = _pwd.text.trim();
                        SharedPreferences sh = await SharedPreferences.getInstance();
                        String? url = sh.getString('url');
                        print('$url iiiiiiiiiiiiiiiiiiiiiiiiii');
                        var response = await http.post(
                          Uri.parse("$url/api/userlogin"),
                          body: {
                            'uname' : uname.toString(),
                            'pwd' : pwd.toString(),
                          },
                        );
                        final result = json.decode(response.body);
                        if (result['status']=='success')
                          {
                            String? uid = result['uid'].toString();
                            String? lid = result['lid'].toString();
                            sh.setString('uid', uid.toString());
                            sh.setString('lid', lid.toString());
                            Navigator.push(context, MaterialPageRoute(builder: (context)=>UserApp()));
                          }
                        else{
                          ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(result['message'])));
                        }
                      }
                    },
                    child: Text('Login'),
                  ),
                ],
              ),
            ),
          ],
        ),
      ), // This trailing comma makes auto-formatting nicer for build methods.
    );
  }
}
