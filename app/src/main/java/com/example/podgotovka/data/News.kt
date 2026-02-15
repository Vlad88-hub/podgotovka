package com.example.podgotovka.data
import com.example.podgotovka.R
import com.google.gson.Gson
import com.google.gson.reflect.TypeToken

data class News(
    val Title:String,
    val Date:String,
    val Text:String
)

fun ReadNewsFromJson(context:android.content.Context):List<News>{
    val jsonString = context.resources.openRawResource(R.raw.news).bufferedReader().use { it.readText() }
    val json = Gson()
    val type = object: TypeToken<List<News>>() {}.type
    return json.fromJson(jsonString, type)
}