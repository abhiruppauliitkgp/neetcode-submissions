class Solution:
    def isValid(self, s: str) -> bool:
        st = []

        for brac in s:
            if(brac in "([{"):
                st.append(brac)

            else:
                if brac == ')':
                    if(st==[]):
                        return False
                    elif(st[-1]=='('):
                        st.pop()
                    else:
                        return False

                if brac == '}':
                    if(st==[]):
                        return False
                    elif(st[-1]=='{'):
                        st.pop()
                    else:
                        return False
                        
                if brac == ']':
                    if(st==[]):
                        return False
                    elif(st[-1]=='['):
                        st.pop()
                    else:
                        return False

        if st == []:
            return True
        else:
            return False