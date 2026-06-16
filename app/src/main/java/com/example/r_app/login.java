package com.example.r_app;

import androidx.appcompat.app.AppCompatActivity;

import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.preference.PreferenceManager;
import android.util.Log;
import android.view.View;
import android.widget.Button;
import android.widget.EditText;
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

public class login extends AppCompatActivity {

    EditText e1,e2;
    Button b1,b2;
    SharedPreferences sh;
    String uname,pwrd;



    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_login);
        sh= PreferenceManager.getDefaultSharedPreferences(getApplicationContext());

        e1 = findViewById(R.id.username);
        e2 = findViewById(R.id.pswd);
        b1 = findViewById(R.id.button2);
        b2 = findViewById(R.id.registernow);

        b1.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View view) {
                uname = e1.getText().toString();
                pwrd = e2.getText().toString();

                if (uname.equalsIgnoreCase("")) {
                    e1.setError("Enter Your Username");
                } else if (pwrd.equalsIgnoreCase("")){
                    e2.setError("Enter Your Password");
            }
                else

            {


                RequestQueue queue = Volley.newRequestQueue(login.this);
                String url = "http://" + sh.getString("ip", "") + ":5000/andr_logincode";

                // Request a string response from the provided URL.
                StringRequest stringRequest = new StringRequest(Request.Method.POST, url, new Response.Listener<String>() {
                    @Override
                    public void onResponse(String response) {
                        // Display the response string.
                        Log.d("+++++++++++++++++", response);
                        try {
                            JSONObject json = new JSONObject(response);
                            String res = json.getString("task");

                            if (res.equalsIgnoreCase("valid")) {
                                String lid = json.getString("lid");


                                String type = json.getString("type");
                                SharedPreferences.Editor edp = sh.edit();
                                edp.putString("lid", lid);
                                edp.commit();
                                if (type.equalsIgnoreCase("user")) {

                                    Toast.makeText(login.this, "successfully logined", Toast.LENGTH_SHORT).show();

//                                    Intent ik = new Intent(getApplicationContext(), homeddd.class);
                                    Intent ik = new Intent(getApplicationContext(), Bottom_home.class);
                                    startActivity(ik);

                                } else {
                                    Toast.makeText(login.this, "invaild username password", Toast.LENGTH_SHORT).show();
                                    Intent ik = new Intent(getApplicationContext(), login.class);
                                    startActivity(ik);

                                }

                            } else {

                                Toast.makeText(login.this, "Invalid username or password", Toast.LENGTH_SHORT).show();

                            }
                        } catch (JSONException e) {
                            e.printStackTrace();
                        }


                    }
                }, new Response.ErrorListener() {
                    @Override
                    public void onErrorResponse(VolleyError error) {


                        Toast.makeText(getApplicationContext(), "Error" + error, Toast.LENGTH_LONG).show();
                    }
                }) {
                    @Override
                    protected Map<String, String> getParams() {
                        Map<String, String> params = new HashMap<String, String>();
                        params.put("un", uname);
                        params.put("ps", pwrd);

                        return params;
                    }
                };
                queue.add(stringRequest);


            }
        }}
        );
        b2.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View view) {
                Intent ii=new Intent(getApplicationContext(),RegistrationofuserActivity.class);
                startActivity(ii);


            }

        });

    }
}