package com.example.r_app;

import androidx.appcompat.app.AppCompatActivity;

import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.preference.PreferenceManager;
import android.view.View;
import android.widget.Button;
import android.widget.EditText;
import android.widget.TableRow;
import android.widget.TextView;
import android.widget.Toast;

public class MainActivity extends AppCompatActivity {

    TableRow t1,t2;
    TextView tv1;
    EditText e1;
    Button b1;
    SharedPreferences sh;
    String ip;



    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        sh= PreferenceManager.getDefaultSharedPreferences(getApplicationContext());

        e1=findViewById(R.id.editTextTextPersonName);


        t1=findViewById(R.id.iptr1);
        t2=findViewById(R.id.iptr2);


        b1=findViewById(R.id.button);
        e1.setText(sh.getString("lid",""));

        b1.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View view) {


                ip = e1.getText().toString();
                if (ip.equalsIgnoreCase("")) {
                    e1.setError("enter your ip");
                } else {
                    SharedPreferences.Editor edp = sh.edit();
                    edp.putString("ip", ip);
                    edp.commit();
                    Intent ik = new Intent(getApplicationContext(), login.class);
                    startActivity(ik);
                    Toast.makeText(MainActivity.this, ip + "ipppp", Toast.LENGTH_SHORT).show();

                }
            }

        });

    }
}