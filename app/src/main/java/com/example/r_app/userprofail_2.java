package com.example.r_app;

import androidx.annotation.RequiresApi;
import androidx.appcompat.app.AppCompatActivity;

import android.app.ProgressDialog;
import android.content.Intent;
import android.content.SharedPreferences;
import android.graphics.drawable.Drawable;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.StrictMode;
import android.preference.PreferenceManager;
import android.util.Log;
import android.util.Patterns;
import android.view.View;
import android.widget.Button;
import android.widget.EditText;
import android.widget.ImageView;
import android.widget.RadioButton;
import android.widget.TextView;
import android.widget.Toast;

import com.android.volley.AuthFailureError;
import com.android.volley.NetworkResponse;
import com.android.volley.Request;
import com.android.volley.RequestQueue;
import com.android.volley.Response;
import com.android.volley.VolleyError;
import com.android.volley.toolbox.StringRequest;
import com.android.volley.toolbox.Volley;

import org.json.JSONException;
import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.InputStream;
import java.util.HashMap;
import java.util.Map;

public class userprofail_2 extends AppCompatActivity {
    EditText e1,e2,e3,e4,e5,e6,e7,e8,e9,e10;

    TextView t1,t2,t3,t4,t5,t6,t7,t8,t9,t10,t11,t12,t13,t14;
    ImageView im;

    Button b1;
    RadioButton r1,r2,r3;
    SharedPreferences sh;
    String first_name,last_name,photo,address,place,post,pin,phone,email,gender,title,url,dob;
    String status="0";
    String PathHolder="";
    byte[] filedt=null;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_userprofail2);

        e1 = findViewById(R.id.edittex1);
//        e2=findViewById(R.id.edittex10);
        e3 = findViewById(R.id.edittex2);
        e4 = findViewById(R.id.edittex3);
        e5 = findViewById(R.id.edittex4);
        e6 = findViewById(R.id.edittex5);
        e7 = findViewById(R.id.edittex6);
        e8 = findViewById(R.id.edittex7);
        e9 = findViewById(R.id.edittex8);
        e10 = findViewById(R.id.edittex9);

        b1 = findViewById(R.id.btn);

        r1 = findViewById(R.id.radioButton7);
        r2 = findViewById(R.id.radioButton8);
        r3 = findViewById(R.id.radioButton9);


        im = findViewById(R.id.img);

        sh = PreferenceManager.getDefaultSharedPreferences(getApplicationContext());
//        view_user_profail
        RequestQueue queue = Volley.newRequestQueue(userprofail_2.this);
        String url = "http://" + sh.getString("ip", "") + ":5000/view_user_profail";

        // Request a string response from the provided URL.
        StringRequest stringRequest = new StringRequest(Request.Method.POST, url, new Response.Listener<String>() {
            @Override
            public void onResponse(String response) {
                // Display the response string.
                Log.d("+++++++++++++++++", response);
                if (android.os.Build.VERSION.SDK_INT > 9) {
                    StrictMode.ThreadPolicy policy = new StrictMode.ThreadPolicy.Builder().permitAll().build();
                    StrictMode.setThreadPolicy(policy);
                }
                try {
                    JSONObject json = new JSONObject(response);
                    java.net.URL thumb_u;
                    try {

                        //thumb_u = new java.net.URL("http://192.168.43.57:5000/static/photo/flyer.jpg");

                        thumb_u = new java.net.URL("http://" + sh.getString("ip", "") + ":5000" + json.getString("photo"));
                        Drawable thumb_d = Drawable.createFromStream(thumb_u.openStream(), "src");
                        im.setImageDrawable(thumb_d);

                    } catch (Exception e) {
                        Log.d("errsssssssssssss", "" + e);
                    }
                    e1.setText(json.getString("last_name"));
                    e3.setText(json.getString("first_name"));
                    e4.setText(json.getString("dob"));
//                   e5.setText(json.getString("gender"));
                    e5.setText(json.getString("address"));
                    e6.setText(json.getString("place"));
                    e7.setText(json.getString("post"));
                    e8.setText(json.getString("pin"));
                    e9.setText(json.getString("phone"));
                    e10.setText(json.getString("email"));
                    String gen = (json.getString("gender"));
                    if (gen.equalsIgnoreCase("male")) {
                        r1.setChecked(true);
                    } else if (gen.equalsIgnoreCase("female")) {
                        r2.setChecked(true);
                    } else {
                        r3.setChecked(true);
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

                params.put("lid", sh.getString("lid", ""));

                return params;
            }
        };
        queue.add(stringRequest);

        im.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {

                Intent intent = new Intent(Intent.ACTION_GET_CONTENT);
                intent.setType("*/*");
//            intent.setType("application/pdf");
                intent.addCategory(Intent.CATEGORY_OPENABLE);
                startActivityForResult(intent, 7);

            }
        });
        b1.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                first_name = e1.getText().toString();
                last_name = e3.getText().toString();
//                photo=e4.getText().toString();
                address = e5.getText().toString();
//                gender=e5.getText().toString();
                place = e6.getText().toString();
                post = e7.getText().toString();
                pin = e8.getText().toString();
                phone = e9.getText().toString();
                email = e10.getText().toString();
//                urname=e10.getText().toString();
//                pswrd=e11.getText().toString();
                dob = e4.getText().toString();
                if (r1.isChecked()) {
                    gender = r1.getText().toString();
                } else if (r2.isChecked()) {
                    gender = r2.getText().toString();
                } else {
                    gender = r3.getText().toString();

                }
                if (first_name.equalsIgnoreCase("")) {
                    e1.setError("enter your first name");
                } else if (last_name.equalsIgnoreCase("'")) {
                    e3.setError("enter your last name");
                } else if (address.equalsIgnoreCase("")) {
                    e5.setError("enter your photo");
                } else if (place.equalsIgnoreCase("")) {
                    e6.setError("enter your place");
                } else if (post.equalsIgnoreCase("")) {
                    e7.setError("enter your post");
                } else if (pin.equalsIgnoreCase("")) {
                    e8.setError("enter your pin");
                } else if (pin.length() != 6) {
                    e8.setError("Minimum 6 nos required");
                    e8.requestFocus();
                } else if (phone.equalsIgnoreCase("")) {
                    e9.setError("enter your phone");
                } else if (phone.length() != 10) {
                    e9.setError("Minimum 10 nos required");
                    e9.requestFocus();
                } else if (email.equalsIgnoreCase("")) {
                    e10.setError("enter your email");
                } else if (!Patterns.EMAIL_ADDRESS.matcher(email).matches()) {
                    e10.setError("Enter Valid Email");
                    e10.requestFocus();
                } else if (dob.equalsIgnoreCase("")) {
                    e4.setError("enter your Date Of Birth");
                }
                if (status.equalsIgnoreCase("0")) {
                    RequestQueue queue = Volley.newRequestQueue(userprofail_2.this);
                    String url = "http://" + sh.getString("ip", "") + ":5000/usr_profile";

                    // Request a string response from the provided URL.
                    StringRequest stringRequest = new StringRequest(Request.Method.POST, url, new Response.Listener<String>() {
                        @Override
                        public void onResponse(String response) {
                            // Display the response string.
                            Log.d("+++++++++++++++++", response);
                            try {
                                JSONObject json = new JSONObject(response);
                                String res = json.getString("task");

                                if (res.equalsIgnoreCase("success")) {
                                    Toast.makeText(userprofail_2.this, "Updated", Toast.LENGTH_SHORT).show();


                                } else {

                                    Toast.makeText(userprofail_2.this, "Invalid", Toast.LENGTH_SHORT).show();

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
                            params.put("lid", sh.getString("lid", ""));
                            params.put("Fname", first_name);
                            params.put("Lname", last_name);
                            params.put("dob", dob);
                            params.put("address", address);
                            params.put("gender", gender);
                            params.put("place", place);
                            params.put("post", post);
                            params.put("pin_code", pin);
                            params.put("phone_number", phone);
                            params.put("email", email);


                            return params;
                        }
                    };
                    queue.add(stringRequest);
                } else {
                    uploadBitmap("");
                }
            }
        });
    }
    ProgressDialog pd;
    private void uploadBitmap(final String title) {
        pd=new ProgressDialog(userprofail_2.this);
        pd.setMessage("Uploading....");
        pd.show();
        String url = "http://" + sh.getString("ip", "") + ":5000/usr_profile";

        VolleyMultipartRequest volleyMultipartRequest = new VolleyMultipartRequest(Request.Method.POST, url,
                new Response.Listener<NetworkResponse>() {
                    @Override
                    public void onResponse(NetworkResponse response1) {
                        pd.dismiss();
                        String x=new String(response1.data);
                        try {
                            JSONObject obj = new JSONObject(new String(response1.data));
//                        Toast.makeText(Upload_agreement.this, "Report Sent Successfully", Toast.LENGTH_LONG).show();
                            if (obj.getString("task").equalsIgnoreCase("success")) {

                                Toast.makeText(userprofail_2.this, "Successfully Updated", Toast.LENGTH_LONG).show();
                                Intent ik=new Intent(getApplicationContext(),MainUserhomeActivity.class);
                                startActivity(ik);

                            } else {
                                Toast.makeText(getApplicationContext(), "failed", Toast.LENGTH_LONG).show();
                            }

                        } catch (Exception e) {
                            Toast.makeText(getApplicationContext(), "Error" + e.getMessage().toString(), Toast.LENGTH_SHORT).show();
                        }


                    }
                },
                new Response.ErrorListener() {
                    @Override
                    public void onErrorResponse(VolleyError error) {
                        Toast.makeText(getApplicationContext(), error.getMessage(), Toast.LENGTH_SHORT).show();
                    }
                }) {

            @Override
            protected Map<String, String> getParams() throws AuthFailureError {
                Map<String, String> params = new HashMap<>();

                params.put("lid", sh.getString("lid", ""));
                params.put("Fname", first_name);
                params.put("Lname", last_name);
                params.put("dob", dob);
                params.put("address", address);
                params.put("gender", gender);
                params.put("place", place);
                params.put("post", post);
                params.put("pin_code", pin);
                params.put("phone_number", phone);
                params.put("email", email);

                return params;
            }

            @Override
            protected Map<String, DataPart> getByteData() {
                Map<String, DataPart> params = new HashMap<>();
                long imagename = System.currentTimeMillis();
                params.put("file", new DataPart(PathHolder , filedt ));









                return params;
            }
        };

        Volley.newRequestQueue(this).add(volleyMultipartRequest);
    }
    @RequiresApi(api = Build.VERSION_CODES.KITKAT)
    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        switch (requestCode) {
            case 7:
                if (resultCode == RESULT_OK) {
                    Uri uri = data.getData();
                    Log.d("File Uri", "File Uri: " + uri.toString());
                    // Get the path
                    try {
                        PathHolder = FileUtils.getPathFromURI(this, uri);
//                        PathHolder = data.getData().getPath();
//                        Toast.makeText(this, PathHolder, Toast.LENGTH_SHORT).show();

                        filedt = getbyteData(PathHolder);
                        Log.d("filedataaa", filedt + "");
//                        Toast.makeText(this, filedt+"", Toast.LENGTH_SHORT).show();
                        status="1";
                    }
                    catch (Exception e){
                        Toast.makeText(this, ""+e.getMessage(), Toast.LENGTH_SHORT).show();
                    }
                }
                break;
        }
    }
    private byte[] getbyteData(String pathHolder) {
        Log.d("path", pathHolder);
        File fil = new File(pathHolder);
        int fln = (int) fil.length();
        byte[] byteArray = null;
        try {
            InputStream inputStream = new FileInputStream(fil);
            ByteArrayOutputStream bos = new ByteArrayOutputStream();
            byte[] b = new byte[fln];
            int bytesRead = 0;

            while ((bytesRead = inputStream.read(b)) != -1) {
                bos.write(b, 0, bytesRead);
            }
            byteArray = bos.toByteArray();
            inputStream.close();
        } catch (Exception e) {
        }
        return byteArray;


    }
    @Override
    public void onBackPressed() {
        super.onBackPressed();
        Intent ik = new Intent(getApplicationContext(), Bottom_home.class);
        startActivity(ik);






    }
}