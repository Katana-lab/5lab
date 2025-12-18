class TagDTO:
    def __init__(self, tag_id, tag_name):
        self.tag_id = tag_id
        self.tag_name = tag_name
    
    def to_dict(self):
        return self.__dict__