package com.orikel.rackssoncosmicsoftwareempire
import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity
import android.widget.TextView
import androidx.constraintlayout.widget.ConstraintLayout
class MainActivity : AppCompatActivity(){
  override fun onCreate(s: Bundle?){
    super.onCreate(s)
    val layout = ConstraintLayout(this)
    val tv = TextView(this)
    tv.text = "Racksson Cosmic Software Empire - Mobile Demo"
    tv.textSize = 18f
    layout.addView(tv)
    setContentView(layout)
  }
}
