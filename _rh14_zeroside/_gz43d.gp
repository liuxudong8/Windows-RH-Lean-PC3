E = ellinit([0,1,1,0,0]);
print("ellrank=", ellrank(E));
print("tam_all=", elltamagawa(E));
print("local43=", elllocalred(E,43));
print("reg=", ellregulator(E));
print("hP=", ellheight(E,[0,0]));
print("prod=", 5.4686895299675838243793677193895219940 * 0.062816507087487649265708791466968686319);
print("Lp1=", ellL1(E,1));