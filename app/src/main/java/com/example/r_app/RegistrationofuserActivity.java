package com.example.r_app;

import androidx.annotation.RequiresApi;
import androidx.appcompat.app.AppCompatActivity;

import android.app.DatePickerDialog;
import android.app.ProgressDialog;
import android.content.Intent;
import android.content.SharedPreferences;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.StrictMode;
import android.preference.PreferenceManager;
import android.util.Log;
import android.util.Patterns;
import android.view.View;
import android.widget.Button;
import android.widget.DatePicker;
import android.widget.EditText;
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
import java.net.FileNameMap;
import java.text.SimpleDateFormat;
import java.util.Calendar;
import java.util.HashMap;
import java.util.Locale;
import java.util.Map;

public class RegistrationofuserActivity extends AppCompatActivity {
    TextView t1,t2,t3,t4,t5,t6,t7,t8,t9,t10,t11,t12,t13;
    EditText e1,e2,e3,e4,e5,e6,e7,e8,e9,e10,e11,e12;
    Button b1,b2;
    RadioButton rb1,rb2,rb3;
    SharedPreferences sh;
    String fname,sname,photo,address,place,post,pin,phone,email,urname,pswrd,gender,title,url,dob;
    String PathHolder="";
    byte[] filedt=null;
    final Calendar myCalendar= Calendar.getInstance();




    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.registrationofuser);

        sh= PreferenceManager.getDefaultSharedPreferences(getApplicationContext());
//        t12=findViewById(R.id.);
//        t13=findViewById(R.id.);
//
        e1=findViewById(R.id.editTextTextPersonName15);
        e2=findViewById(R.id.editTextTextPersonName16);
        e3=findViewById(R.id.editTextTextPersonName17);
        e4=findViewById(R.id.editTextTextPersonName20);
        e5=findViewById(R.id.editTextTextPersonName21);
        e6=findViewById(R.id.editTextTextPersonName22);
        e7=findViewById(R.id.editTextTextPersonName23);
        e8=findViewById(R.id.editTextTextPersonName24);
        e9=findViewById(R.id.editTextTextPersonName25);
        e10=findViewById(R.id.editTextTextPersonName26);
        e11=findViewById(R.id.editTextTextPassword3);
        e12=findViewById(R.id.editTextText10);

        rb1=findViewById(R.id.radioButton3);
        rb2=findViewById(R.id.radioButton);
        rb3=findViewById(R.id.radioButton2);

        b1=findViewById(R.id.button16);
        b2=findViewById(R.id.button15);

        if (android.os.Build.VERSION.SDK_INT > 9) {
            StrictMode.ThreadPolicy policy = new StrictMode.ThreadPolicy.Builder().permitAll().build();
            StrictMode.setThreadPolicy(policy);
        }

        DatePickerDialog.OnDateSetListener date =new DatePickerDialog.OnDateSetListener() {
            @Override
            public void onDateSet(DatePicker view, int year, int month, int day) {
                myCalendar.set(Calendar.YEAR, year);
                myCalendar.set(Calendar.MONTH,month);
                myCalendar.set(Calendar.DAY_OF_MONTH,day);
                updateLabel();
            }
        };
        e12.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View view) {
                new DatePickerDialog(RegistrationofuserActivity.this,date,myCalendar.get(Calendar.YEAR),myCalendar.get(Calendar.MONTH),myCalendar.get(Calendar.DAY_OF_MONTH)).show();
            }
        });

        b1.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View view) {

                Intent intent = new Intent(Intent.ACTION_GET_CONTENT);
                intent.setType("*/*");
//            intent.setType("application/pdf");
                intent.addCategory(Intent.CATEGORY_OPENABLE);
                startActivityForResult(intent, 7);

            }
        });
        b2.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View view) {
                fname=e1.getText().toString();
                sname=e2.getText().toString();
                photo=e3.getText().toString();
                address=e4.getText().toString();
                place=e5.getText().toString();
                post=e6.getText().toString();
                pin=e7.getText().toString();
                phone=e8.getText().toString();
                email=e9.getText().toString();
                urname=e10.getText().toString();
                pswrd=e11.getText().toString();
                dob=e12.getText().toString();
                if(rb1.isChecked()){
                    gender=rb1.getText().toString();
                }
                else if(rb2.isChecked()){
                    gender=rb2.getText().toString();
                }
                else{
                    gender=rb3.getText().toString();

                }
                if (fname.equalsIgnoreCase("")){
                    e1.setError("enter your first name");
                } else if (sname.equalsIgnoreCase("'")) {
                    e2.setError("enter your last name");
                } else if (photo.equalsIgnoreCase("")) {
                    e3.setError("enter your photo");
                } else if (address.equalsIgnoreCase("")) {
                    e4.setError("enter your address");
                } else if (place.equalsIgnoreCase("")) {
                    e5.setError("enter your place");
                } else if (post.equalsIgnoreCase("")) {
                    e6.setError("enter your post");
                } else if (pin.equalsIgnoreCase("")) {
                    e7.setError("enter your pin");
                }else if(pin.length() != 6)
                {
                    e7.setError("Minimum 10 nos required");
                    e7.requestFocus();
                }


                else if (phone.equalsIgnoreCase("")) {
                    e8.setError("enter your phone");
                }else if(phone.length() != 10)
                {
                    e8.setError("Minimum 10 nos required");
                    e8.requestFocus();
                }


                else if (email.equalsIgnoreCase("")) {
                    e9.setError("enter your email");
                }else if(!Patterns.EMAIL_ADDRESS.matcher(email).matches())
                {
                    e9.setError("Enter Valid Email");
                    e9.requestFocus();
                }

                else if (urname.equalsIgnoreCase("")) {
                    e10.setError("enter your username");
                } else if (pswrd.equalsIgnoreCase("")) {
                    e11.setError("enter your password");
                } else if (dob.equalsIgnoreCase("")) {
                    e12.setError("enter your Date Of Birth");
                }
                else{

                url = "http://" + sh.getString("ip","") + ":5000/andr_registration";


                uploadBitmap(title);





            }}
        });




    }

    ProgressDialog pd;
    private void uploadBitmap(final String title) {
        pd=new ProgressDialog(RegistrationofuserActivity.this);
        pd.setMessage("Uploading....");
        pd.show();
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

                                Toast.makeText(RegistrationofuserActivity.this, "Successfully uploaded", Toast.LENGTH_LONG).show();
                                Intent i=new Intent(getApplicationContext(),login.class);
                                startActivity(i);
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


                params.put("Fname", fname);
                params.put("Lname", sname);
                params.put("gender", gender);
                params.put("address", address);
                params.put("place", place);
                params.put("post", post);
                params.put("pin_code", pin);
                params.put("phone_number", phone);
                params.put("email_id", email);
                params.put("username", urname);
                params.put("password", pswrd);
                params.put("dob", dob);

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
                        e3.setText(PathHolder);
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
    private void updateLabel(){
        String myFormat="yyyy-dd-MM";
        SimpleDateFormat dateFormat=new SimpleDateFormat(myFormat, Locale.US);
        e12.setText(dateFormat.format(myCalendar.getTime()));
    }

}