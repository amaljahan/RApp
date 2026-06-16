package com.example.r_app;

import androidx.appcompat.app.AppCompatActivity;

import android.content.SharedPreferences;
import android.os.Bundle;
import android.preference.PreferenceManager;
import android.util.Log;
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

public class ViewstatusActivity extends AppCompatActivity {
    ListView vsl1;
    SharedPreferences sh;
    ArrayList<String> company,pwd_officer,status,photo;

    String url;


    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.viewstatus);

        sh= PreferenceManager.getDefaultSharedPreferences(getApplicationContext());
        vsl1=findViewById(R.id.vslistview1);

        url ="http://"+sh.getString("ip", "") + ":5000/view_status";
        RequestQueue queue = Volley.newRequestQueue(ViewstatusActivity.this);

        StringRequest stringRequest = new StringRequest(Request.Method.POST, url,new Response.Listener<String>() {
            @Override
            public void onResponse(String response) {
                // Display the response string.
                Log.d("+++++++++++++++++",response);
                try {

                    JSONArray ar=new JSONArray(response);
                    company= new ArrayList<>();
                    pwd_officer= new ArrayList<>();
                    status= new ArrayList<>();
//                    gender=new ArrayList<>();
                    photo=new ArrayList<>();

                    for(int i=0;i<ar.length();i++)
                    {
                        JSONObject jo=ar.getJSONObject(i);
                        company.add(jo.getString("company"));
                        pwd_officer.add(jo.getString("pwd_officer"));
                        status.add(jo.getString("status"));
//                        gender.add(jo.getString("gender"));
                        photo.add(jo.getString("photo"));


                    }

                    // ArrayAdapter<String> ad=new ArrayAdapter<>(Home.this,android.R.layout.simple_list_item_1,name);
                    //lv.setAdapter(ad);

                    vsl1.setAdapter(new custom_status(ViewstatusActivity.this,company,pwd_officer,status,photo));
//                    l1.setOnItemClickListener(viewuser.this);

                } catch (Exception e) {
                    Log.d("=========", e.toString());
                }


            }

        }, new Response.ErrorListener() {
            @Override
            public void onErrorResponse(VolleyError error) {

                Toast.makeText(ViewstatusActivity.this, "err"+error, Toast.LENGTH_SHORT).show();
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