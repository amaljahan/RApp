package com.example.r_app;

import androidx.appcompat.app.AppCompatActivity;

import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.preference.PreferenceManager;
import android.util.Log;
import android.view.View;
import android.widget.Button;
import android.widget.TableRow;
import android.widget.TextView;
import android.widget.Toast;

import com.android.volley.Request;
import com.android.volley.RequestQueue;
import com.android.volley.Response;
import com.android.volley.VolleyError;
import com.android.volley.toolbox.StringRequest;
import com.android.volley.toolbox.Volley;

import org.json.JSONException;
import org.json.JSONObject;

import java.util.HashMap;
import java.util.Map;

public class MainUserhomeActivity extends AppCompatActivity {
    TableRow t1;
    TextView tv1;
    Button b1,b2,b3,b4,b5,b6;
    SharedPreferences sh;



    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main_userhome);
        sh= PreferenceManager.getDefaultSharedPreferences(getApplicationContext());

        t1=findViewById(R.id.usrhometr1);

        tv1=findViewById(R.id.COMPLAINTS);

        b1=findViewById(R.id.button7 );
        b2=findViewById(R.id.button9);
        b3=findViewById(R.id.button8);
        b4=findViewById(R.id.button11);
        b5=findViewById(R.id.button6);
        b6=findViewById(R.id.button19);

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

        b4.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View view) {
                Intent ii=new Intent(getApplicationContext(),SendratingActivity.class);
                startActivity(ii);

            }

        });
        b5.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View view) {
                Intent ii=new Intent(getApplicationContext(),login.class);
                startActivity(ii);

            }

        });
        b6.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View view) {
                Intent ii=new Intent(getApplicationContext(),ViewstatusActivity.class);
                startActivity(ii);

            }

        });



    }
}