package com.example.r_app;

import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.preference.PreferenceManager;
import android.view.MenuItem;
import android.view.View;
import android.widget.ImageButton;

import com.google.android.material.bottomnavigation.BottomNavigationView;

import androidx.annotation.NonNull;
import androidx.appcompat.app.AppCompatActivity;
import androidx.navigation.NavController;
import androidx.navigation.Navigation;
import androidx.navigation.ui.AppBarConfiguration;
import androidx.navigation.ui.NavigationUI;

import com.example.r_app.databinding.ActivityBottomHomeBinding;
import com.google.android.material.navigation.NavigationBarView;

public class Bottom_home extends AppCompatActivity implements NavigationBarView.OnItemSelectedListener {

    private ActivityBottomHomeBinding binding;
    ImageButton b1,b2,b3,b4,b5,b6;

    SharedPreferences sh;
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        binding = ActivityBottomHomeBinding.inflate(getLayoutInflater());
        setContentView(binding.getRoot());

        sh= PreferenceManager.getDefaultSharedPreferences(getApplicationContext());

        b1=findViewById(R.id.imageButton);
        b2=findViewById(R.id.imageButton6);
        b3=findViewById(R.id.imageButton4);
        b4=findViewById(R.id.imageButton5);
        b5=findViewById(R.id.imageButton10);
        b6=findViewById(R.id.imageButton11);



        BottomNavigationView navView = findViewById(R.id.nav_view);
        navView.setOnItemSelectedListener(this);
        // Passing each menu ID as a set of Ids because each
        // menu should be considered as top level destinations.
        AppBarConfiguration appBarConfiguration = new AppBarConfiguration.Builder(
                R.id.navigation_home, R.id.navigation_dashboard, R.id.navigation_notifications)
                .build();
//        NavController navController = Navigation.findNavController(this, R.id.nav_host_fragment_activity_bottom_home);
//        NavigationUI.setupActionBarWithNavController(this, navController, appBarConfiguration);
//        NavigationUI.setupWithNavController(binding.navView, navController);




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
                Intent ii=new Intent(getApplicationContext(),userprofail_2.class);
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

    @Override
    public boolean onNavigationItemSelected(@NonNull MenuItem item) {
        int id=item.getItemId();

        if(id==R.id.navigation_home)
        {
            startActivity(new Intent(getApplicationContext(),homeddd.class));
        }if(id==R.id.navigation_dashboard)
        {
            startActivity(new Intent(getApplicationContext(), MainAddcomplaintActivity.class));
        }if(id==R.id.navigation_profife)
        {
            startActivity(new Intent(getApplicationContext(), userprofail.class));
        }
        return true;
    }
}