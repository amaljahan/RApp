package com.example.r_app;

import androidx.appcompat.app.AppCompatActivity;

import android.content.Intent;
import android.content.SharedPreferences;
import android.media.Rating;
import android.os.Bundle;
import android.preference.PreferenceManager;
import android.util.Log;
import android.view.View;
import android.widget.Button;
import android.widget.EditText;
import android.widget.RatingBar;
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

public class SendratingActivity extends AppCompatActivity {
    TableRow tr1,tr2,tr3;
    TextView tv1,tv2;
    EditText e1;
    RatingBar r1;
    Button b1;
    SharedPreferences sh;
    String rating,feedback;



    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.sendrating);
        sh= PreferenceManager.getDefaultSharedPreferences(getApplicationContext());

        tr1=findViewById(R.id.sndratingtr1);
        tr2=findViewById(R.id.sndratingtr2);
        tr3=findViewById(R.id.sndratingtr3);

        tv1 =findViewById(R.id.textView2);
        tv2=findViewById(R.id.textView);

        e1=findViewById(R.id.editTextTextPersonName9);

        r1=findViewById(R.id.ratingBar);

        b1=findViewById(R.id.button12);
        b1.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View view) {
                rating=String.valueOf(r1.getRating());
                feedback=e1.getText().toString();
                RequestQueue queue = Volley.newRequestQueue(SendratingActivity.this);
                String url = "http://" + sh.getString("ip","") + ":5000/sendrating";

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
//                                String lid = json.getString("lid");
//                                SharedPreferences.Editor edp = sh.edit();
//                                edp.putString("lid", lid);
//                                edp.commit();
                                Intent ik = new Intent(getApplicationContext(), MainUserhomeActivity.class);
                                startActivity(ik);

                            } else {

                                Toast.makeText(SendratingActivity.this, "Succefully Added", Toast.LENGTH_SHORT).show();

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
                        params.put("lid",sh.getString("lid",""));
                        params.put("rating", rating);
                        params.put("review", feedback);


                        return params;
                    }
                };
                queue.add(stringRequest);




            }
        });



    }
}