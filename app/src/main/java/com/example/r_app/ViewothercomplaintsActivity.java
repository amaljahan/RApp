package com.example.r_app;

import androidx.appcompat.app.AppCompatActivity;

import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.preference.PreferenceManager;
import android.util.Log;
import android.view.View;
import android.widget.Button;
import android.widget.ListView;
import android.widget.Toast;

import com.android.volley.Request;
import com.android.volley.RequestQueue;
import com.android.volley.Response;
import com.android.volley.VolleyError;
import com.android.volley.toolbox.StringRequest;
import com.android.volley.toolbox.Volley;

import org.json.JSONArray;
import org.json.JSONObject;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.Map;

public class ViewothercomplaintsActivity extends AppCompatActivity {
    ListView ocl1;

    Button b1;
    ArrayList<String>first_name,last_name,complaints,date,status,image,cid,cnt,tot;

    String url;
    SharedPreferences sh;

    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.viewothercomplaints);
        sh= PreferenceManager.getDefaultSharedPreferences(getApplicationContext());

        ocl1 = findViewById(R.id.oclistview1);
        b1 = findViewById(R.id.button20);

        b1.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View view) {
                Intent ii=new Intent(getApplicationContext(),MainViewSupportComplaintActivity.class);
                startActivity(ii);

            }

        });


        sh= PreferenceManager.getDefaultSharedPreferences(getApplicationContext());

        ocl1=findViewById(R.id.oclistview1);

        url ="http://"+sh.getString("ip", "") + ":5000/view_other_complaints";
        RequestQueue queue = Volley.newRequestQueue(ViewothercomplaintsActivity.this);

        StringRequest stringRequest = new StringRequest(Request.Method.POST, url,new Response.Listener<String>() {
            @Override
            public void onResponse(String response) {
                // Display the response string.
                Log.d("+++++++++++++++++",response);
                try {

                    JSONArray ar=new JSONArray(response);
                    first_name= new ArrayList<>();
                    last_name= new ArrayList<>();
                    complaints= new ArrayList<>();
                    date=new ArrayList<>();
                    status=new ArrayList<>();
                    image=new ArrayList<>();
                    cid=new ArrayList<>();
                    cnt=new ArrayList<>();
                    tot=new ArrayList<>();
                    for(int i=0;i<ar.length();i++)
                    {
                        JSONObject jo=ar.getJSONObject(i);
                        first_name.add(jo.getString("first_name"));
                        last_name.add(jo.getString("last_name"));
                        complaints.add(jo.getString("complaints"));
                        date.add(jo.getString("date"));
                        status.add(jo.getString("status"));
                        image.add(jo.getString("image"));
                        cid.add(jo.getString("cid"));
                        cnt.add(jo.getString("cnt"));
                        tot.add(jo.getString("tot"));


                    }

                    // ArrayAdapter<String> ad=new ArrayAdapter<>(Home.this,android.R.layout.simple_list_item_1,name);
                    //lv.setAdapter(ad);

                    ocl1.setAdapter(new custom_othercomplaints(  ViewothercomplaintsActivity.this,first_name,last_name,complaints,date,status,image,cid,cnt,tot));

                } catch (Exception e) {
                    Log.d("=========", e.toString());
                }


            }

        }, new Response.ErrorListener() {
            @Override
            public void onErrorResponse(VolleyError error) {

                Toast.makeText(ViewothercomplaintsActivity.this, "err"+error, Toast.LENGTH_SHORT).show();
            }
        }) {
            @Override
            protected Map<String, String> getParams() {
                Map<String, String> params = new HashMap<>();
                params.put("lid",sh.getString("lid",""));

                return params;
            }
        };
        queue.add(stringRequest);
    }



}