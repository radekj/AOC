import scala.io.Source

case class Part(
  red: Int = 0,
  green: Int = 0,
  blue: Int = 0
)

case class Game(
  gid: Int,
  parts: List[Part]
) {
  def isValid: Boolean = parts.forall(part => part.red <= 12 && part.green <= 13 && part.blue <= 14)
  def minRed: Int = parts.map(_.red).max
  def minGreen: Int = parts.map(_.green).max
  def minBlue: Int = parts.map(_.blue).max
}

object Main extends App {
  def readInput(filename: String): String = Source.fromFile(filename).getLines.mkString("\n")

  def parseInput(data: String): List[Game] = {
    data.split("\n").map { line =>
      val Array(gidStr, partsStr) = line.split(":").map(_.trim)
      val gid = gidStr.split(" ")(1).toInt
      val parts = partsStr.split(";").map(_.trim).filter(_.nonEmpty).map { partStr =>
        val colors = partStr.split(",").map(_.trim).filter(_.nonEmpty).map { colorStr =>
          val Array(amount, color) = colorStr.split(" ")
          (color, amount.toInt)
        }.toMap
        Part(colors.getOrElse("red", 0), colors.getOrElse("green", 0), colors.getOrElse("blue", 0))
      }.toList
      Game(gid, parts)
    }.toList
  }

  def calculate(data: String): Int = {
    parseInput(data).filter(_.isValid).map(_.gid).sum
  }

  def calculate2(data: String): Int = {
    parseInput(data).map(game => game.minRed * game.minGreen * game.minBlue).sum
  }

  val inputData = readInput("input.txt")
  val result = calculate(inputData)
  val result2 = calculate2(inputData)
  println(s"RESULT: $result")
  println(s"RESULT2: $result2")
}
