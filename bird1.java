package oops;
class forest{
	 void forest(int a) {
		System.out.println("trees  gives oxygen "+a);
	}
}
class plant extends forest{
	void  plant(int a,float b) {
		System.out.println("plant gives oxygen "+(a+b));
	}
}
class leaves extends plant{
	void leaves(int a,int b,int c) {
		System.out.println("leaves gives green "+(a*b*c));
	}
}
public class bird1 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		leaves p1 = new leaves();
		p1.forest(5);
		p1.plant(53, 2.36f);
		p1.leaves(5, 2, 3);
		

	}

}
