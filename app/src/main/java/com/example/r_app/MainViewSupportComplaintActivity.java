package com.example.r_app;

import androidx.appcompat.app.AppCompatActivity;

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
import java.util.List;
import java.util.Map;

public class MainViewSupportComplaintActivity extends AppCompatActivity {
    Button b1;
    ListView vscl2;

    ArrayList<String> fname,lname,date,comments,photo;

    String url;
    SharedPreferences sh;


    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main_view_support_complaint);
        sh= PreferenceManager.getDefaultSharedPreferences(getApplicationContext());

        vscl2=findViewById(R.id.vsclist2);


        url ="http://"+sh.getString("ip", "") + ":5000/view_support";
        RequestQueue queue = Volley.newRequestQueue(MainViewSupportComplaintActivity.this);

        StringRequest stringRequest = new StringRequest(Request.Method.POST, url,new Response.Listener<String>() {
            @Override
            public void onResponse(String response) {
                // Display the response string.
                Log.d("+++++++++++++++++",response);
                try {

                    JSONArray ar=new JSONArray(response);
                    fname= new ArrayList<>();
                    lname= new ArrayList<>();
                    date= new ArrayList<>();
                    comments=new ArrayList<>();
                    photo=new ArrayList<>();

                    for(int i=0;i<ar.length();i++)
                    {
                        JSONObject jo=ar.getJSONObject(i);
                        fname.add(jo.getString("fname"));
                        lname.add(jo.getString("lname"));
                        date.add(jo.getString("date"));
                        comments.add(jo.getString("status"));
                        photo.add(jo.getString("photo"));


                    }

                    // ArrayAdapter<String> ad=new ArrayAdapter<>(Home.this,android.R.layout.simple_list_item_1,name);
                    //lv.setAdapter(ad);

                    vscl2.setAdapter(new custom_supportcomplaints(MainViewSupportComplaintActivity.this,fname,lname,date,comments,photo));
//                    l1.setOnItemClickListener(viewuser.this);

                } catch (Exception e) {
                    Log.d("=========", e.toString());
                }


            }

        }, new Response.ErrorListener() {
            @Override
            public void onErrorResponse(VolleyError error) {

                Toast.makeText(MainViewSupportComplaintActivity.this, "err"+error, Toast.LENGTH_SHORT).show();
            }
        }) {
            @Override
            protected Map<String, String> getParams() {
                Map<String, String> params = new HashMap<>();

                return params;
            }
        };
        queue.add(stringRequest);
    }
}