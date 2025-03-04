package oops;
class parenttiger{
	void eat()
	{
		System.out.println("Tiger is eating");
	}
}
class childtiger extends parenttiger{
	void play()
	{
		System.out.println("Child Tiger is playing");
	}
}
interface pet{
	void dance();
}
class breed extends childtiger implements pet{
	void day()
	{
		System.out.println("today day is nice");
	}

	@Override
	public void dance() {
		// TODO Auto-generated method stub
		
	}
	
}

public class hybrid {

	public static void main(String[] args) {
		breed b=new breed();
		b.play();

	}

}
