package com.example.podgotovka

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.mandatorySystemGesturesPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material3.Card
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.tooling.preview.Preview
import androidx.compose.ui.unit.dp
import com.example.podgotovka.data.News
import com.example.podgotovka.data.ReadNewsFromJson
import com.example.podgotovka.ui.theme.PodgotovkaTheme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            PodgotovkaTheme {
                  Main()


            }
        }
    }
}

@Composable
fun Main(){
    val context = LocalContext.current
    val newsList = remember{ReadNewsFromJson(context)}
    Column(modifier = Modifier.fillMaxSize()) {
        Text(
            text = "news"
        )
        LazyColumn() {
            items(newsList) {news ->
                NewsCard(news)
            }
        }
    }
}

@Composable
fun NewsCard(news: News){
    Card(modifier = Modifier.fillMaxWidth()) {
        Column(modifier = Modifier.padding(16.dp)) {
            Text(
                text = news.Title
            )
            Spacer(modifier = Modifier.height(4.dp))
            Text(
                text = news.Date
            )
            Spacer(modifier = Modifier.height(4.dp))
            Text(
                text = news.Text
            )
            Spacer(modifier = Modifier.height(4.dp))
        }
    }
}

