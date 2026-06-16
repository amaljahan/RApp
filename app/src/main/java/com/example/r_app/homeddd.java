package com.example.r_app;

import androidx.appcompat.app.AppCompatActivity;

import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.preference.PreferenceManager;
import android.view.View;
import android.widget.Button;
import android.widget.ImageButton;
import android.widget.TableRow;
import android.widget.TextView;

public class homeddd extends AppCompatActivity {
    ImageButton b1,b2,b3,b4,b5,b6;

    SharedPreferences sh;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_homeddd);
        sh= PreferenceManager.getDefaultSharedPreferences(getApplicationContext());

        b1=findViewById(R.id.imageButton);
        b2=findViewById(R.id.imageButton6);
        b3=findViewById(R.id.imageButton4);
        b4=findViewById(R.id.imageButton5);
        b5=findViewById(R.id.imageButton10);
        b6=findViewById(R.id.imageButton11);


        b1.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View view) {
                Intent ii=new Intent(getApplicationContext(),MainViewcomplaintsActivity.class);
                startActivity(ii);

            }

        });
        b2.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View view) {
                Intent ii=new Intent(getApplicationContext(),ViewothercomplaintsActivity.class);
                startActivity(ii);

            }

        });
        b3.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View view) {
                Intent ii=new Intent(getApplicationContext(),userprofail.class);
                startActivity(ii);

            }

        });

        b5.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View view) {
                Intent ii=new Intent(getApplicationContext(),SendratingActivity.class);
                startActivity(ii);

            }

        });
        b6.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View view) {
                Intent ii=new Intent(getApplicationContext(),login.class);
                startActivity(ii);

            }

        });
        b4.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View view) {
                Intent ii=new Intent(getApplicationContext(),ViewstatusActivity.class);
                startActivity(ii);

            }

        });




    }
}

