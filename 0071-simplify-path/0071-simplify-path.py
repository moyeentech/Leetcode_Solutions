class Solution(object):
    def simplifyPath(self, path):
        """
        :type path: str
        :rtype: str
        """
        path=path.split("/")
        st=[]
        for ch in path:
            if ch=="" or ch==".":
                continue
            elif ch=="..":
                if len(st)!=0:
                    st.pop()
            else:
                st.append(ch)
        return ("/"+"/".join(st))